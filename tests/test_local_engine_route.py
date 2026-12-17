"""The local route against a deterministic loopback test server.

The server replays the bytes pcc-llm's engine wrote for the same requests
(see ``loopback_engine``); it is labeled as a test server and decides
nothing. A stopped server is a real closed port on 127.0.0.1.
"""

import json
from pathlib import Path

import pytest

from harness.agent_runtime import AgentConfig, AgentLoop, PromptRuntime
from harness.model_runtime import (
    ContextExceeded,
    DeepSeekSseProvider,
    EngineRefused,
    LocalEngineProvider,
    ModelMessage,
    ModelProviderRegistry,
    ModelRequest,
    ModelRouteError,
    ModelUnavailable,
    engine_fingerprint,
    loopback_base_url,
    parse_engine_models,
)
from harness.session_runtime import Session, SessionHeader
from harness.tool_runtime import Cancellation, OperationCancelled, ToolSchema, create_default_tools

from loopback_engine import Answer, HostTestTransport, ReplayServer, split_events


FIXTURES = Path(__file__).parent / "fixtures" / "local_engine"
MODELS = (FIXTURES / "models.json").read_bytes()
STORY = (FIXTURES / "story.sse").read_bytes()
STORY_EVENTS = split_events(STORY)
AGENT_REFUSED = (FIXTURES / "agent-refused.json").read_bytes()
TEMPERATURE_REFUSED = (FIXTURES / "temperature-refused.json").read_bytes()
STORY_TEXT = ", there was a little girl named Lily. She loved"
LONG = "The little dog ran to the park and played with a red ball. " * 30
READ_FILE = ToolSchema(
    "read_file", "Read a file of the workspace",
    {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]},
)


def story_request(**fields):
    return ModelRequest(
        "local", "stories15M", "", [ModelMessage("user", "Once upon a time")], [], 12, **fields
    )


def agent_request():
    return ModelRequest("local", "stories15M", LONG, [ModelMessage("user", "Hi")], [READ_FILE], 16)


def route(server):
    transport = HostTestTransport()
    return transport, LocalEngineProvider(transport, server.url, "stories15M")


def records(data: bytes):
    return [json.loads(event[6:]) for event in split_events(data) if event != b"data: [DONE]\n\n"]


@pytest.mark.parametrize("url", [
    "http://127.0.0.1:8080/v1", "http://localhost:1/v1/", "http://[::1]:65535/v1",
])
def test_local_route_accepts_loopback_only(url):
    assert loopback_base_url(url) == url.rstrip("/")


@pytest.mark.parametrize("url", [
    "https://127.0.0.1:8080/v1", "http://10.0.0.2:8080/v1", "http://0.0.0.0:8080/v1",
    "http://127.0.0.1.example.com:80/v1", "http://api.deepseek.com:443/v1",
    "http://127.0.0.1/v1", "http://127.0.0.1:0/v1", "http://127.0.0.1:65536/v1",
    "http://127.0.0.1:8080", "http://127.0.0.1:8080/v2", "http://127.0.0.1:+80/v1",
])
def test_local_route_refuses_other_urls(url):
    with pytest.raises(ValueError):
        LocalEngineProvider(HostTestTransport(), url, "stories15M")


def test_route_reports_the_engines_window_budget_and_identity():
    limits = parse_engine_models(MODELS.decode(), "stories15M")
    assert (limits.context_window, limits.max_output_tokens) == (256, 255)
    assert limits.revision == "pcc-llm-engine-1" and limits.owner == "pcc-inprocess"
    # The fingerprint is the one every recorded event carries.
    assert all(r["system_fingerprint"] == limits.fingerprint for r in records(STORY))
    assert limits.fingerprint == engine_fingerprint(
        limits.engine_model, limits.engine_tokenizer, limits.revision
    )


def test_story_streams_the_engines_text_usage_and_identity():
    published = []
    with ReplayServer([Answer(body=MODELS), Answer(events=STORY_EVENTS),
                       Answer(events=STORY_EVENTS)]) as server:
        transport, provider = route(server)
        result = provider.complete(story_request(on_chunk=published.append))
        again = provider.complete(story_request())
    assert server.errors == []
    assert result.text == STORY_TEXT and again.text == STORY_TEXT
    assert result.stop_reason == "length"
    assert (result.input_tokens, result.output_tokens) == (5, 12)
    assert result.engine is provider.limits and result.engine.revision == "pcc-llm-engine-1"
    assert len(published) == len(result.chunks) and len(published) > 10
    assert transport.closed == 2
    # The window is read once; each request is the encoder's, greedy, with a budget.
    assert [(e.method, e.path) for e in server.exchanges] == [
        ("GET", "/v1/models"), ("POST", "/v1/chat/completions"), ("POST", "/v1/chat/completions"),
    ]
    post = server.exchanges[1]
    assert post.headers["content-type"] == "application/json"
    assert post.headers["accept"] == "text/event-stream"
    assert json.loads(post.body) == {
        "model": "stories15M", "messages": [{"role": "user", "content": "Once upon a time"}],
        "stream": True, "stream_options": {"include_usage": True}, "max_tokens": 12,
        "temperature": 0,
    }


def test_cancellation_closes_the_engines_stream():
    cancellation = Cancellation()
    seen = []

    def on_chunk(chunk):
        if chunk.kind == "text":
            seen.append(chunk.text)
            if len(seen) == 2:
                cancellation.cancel("user stopped")

    with ReplayServer([Answer(body=MODELS), Answer(events=STORY_EVENTS, pace=0.5)]) as server:
        transport, provider = route(server)
        with pytest.raises(OperationCancelled):
            provider.complete(story_request(cancellation=cancellation, on_chunk=on_chunk))
        stream = server.exchanges[1]
        assert stream.done.wait(10)
    assert server.errors == []
    assert seen == [",", " there"]
    assert stream.peer_closed and stream.written < len(STORY_EVENTS)
    assert transport.closed == 1


def test_window_refusal_is_context_exceeded():
    with ReplayServer([Answer(body=MODELS), Answer(status=400, body=AGENT_REFUSED)]) as server:
        _, provider = route(server)
        with pytest.raises(ContextExceeded) as caught:
            provider.complete(agent_request())
    assert caught.value.code == "context-exceeded"
    assert caught.value.message == (
        "This model's maximum context length is 256 tokens. However, you requested "
        "482 tokens (466 in the messages, 16 in the completion)."
    )
    body = json.loads(server.exchanges[1].body)
    assert body["messages"] == [{"role": "system", "content": LONG}, {"role": "user", "content": "Hi"}]
    assert [tool["function"]["name"] for tool in body["tools"]] == ["read_file"]
    assert body["max_tokens"] == 16


def test_other_refusals_keep_the_engines_code():
    with ReplayServer([Answer(body=MODELS), Answer(status=400, body=TEMPERATURE_REFUSED)]) as server:
        _, provider = route(server)
        with pytest.raises(EngineRefused) as caught:
            provider.complete(story_request(temperature=0.7))
    assert (caught.value.code, caught.value.status, caught.value.engine_code) == (
        "engine-refused", 400, "unsupported"
    )
    assert json.loads(server.exchanges[1].body)["temperature"] == 0.7


def test_stopped_engine_is_model_unavailable():
    server = ReplayServer([])
    server.close()
    _, provider = route(server)
    with pytest.raises(ModelUnavailable) as caught:
        provider.complete(story_request())
    assert caught.value.code == "model-unavailable"
    assert server.url in caught.value.message


def test_engine_lost_during_a_stream_is_model_unavailable():
    with ReplayServer([Answer(body=MODELS), Answer(events=STORY_EVENTS, cut_after=3),
                       Answer(body=MODELS), Answer(events=STORY_EVENTS)]) as server:
        transport, provider = route(server)
        with pytest.raises(ModelUnavailable):
            provider.complete(story_request())
        assert provider.limits is None and transport.closed == 1
        # The next request reads the engine's identity again.
        assert provider.complete(story_request()).text == STORY_TEXT
    assert [e.path for e in server.exchanges] == [
        "/v1/models", "/v1/chat/completions", "/v1/models", "/v1/chat/completions",
    ]


def test_stream_without_done_is_a_protocol_error():
    with ReplayServer([Answer(body=MODELS), Answer(events=STORY_EVENTS[:-1])]) as server:
        _, provider = route(server)
        with pytest.raises(ModelRouteError) as caught:
            provider.complete(story_request())
    assert caught.value.code == "engine-protocol"


def test_response_from_another_engine_is_refused():
    other = MODELS.replace(b'"pcc-llm-engine-1"', b'"pcc-llm-engine-0"')
    with ReplayServer([Answer(body=other), Answer(events=STORY_EVENTS)]) as server:
        _, provider = route(server)
        with pytest.raises(ModelRouteError) as caught:
            provider.complete(story_request())
    assert caught.value.code == "engine-changed"
    assert provider.limits is None


def test_unserved_model_is_unavailable_without_a_request():
    with ReplayServer([Answer(body=MODELS)]) as server:
        provider = LocalEngineProvider(HostTestTransport(), server.url, "deepseek-coder-1.3b")
        with pytest.raises(ModelUnavailable, match="does not serve the model deepseek-coder-1.3b"):
            provider.complete(ModelRequest("local", "deepseek-coder-1.3b", "", [], [], 8))
    assert [e.path for e in server.exchanges] == ["/v1/models"]


@pytest.mark.parametrize("text", [
    "not json", "{}", '{"data":[{"id":"stories15M"}]}',
    '{"data":[{"id":"stories15M","context_window":0,"max_output_tokens":1,"engine":{}}]}',
    '{"data":[{"id":"stories15M","context_window":true,"max_output_tokens":1,"engine":{}}]}',
    '{"data":[{"id":"stories15M","context_window":2,"max_output_tokens":1,"engine":{"model":"m"}}]}',
])
def test_malformed_models_body_is_a_protocol_error(text):
    with pytest.raises(ModelRouteError) as caught:
        parse_engine_models(text, "stories15M")
    assert caught.value.code == "engine-protocol"


class RecordingCloud:
    def __init__(self):
        self.calls = []

    def post_sse(self, url, headers, body, cancellation=None):
        self.calls.append(url)
        return ["data: [DONE]\n\n"]


def local_agent(url):
    session = Session(SessionHeader("main", 0))
    prompt = PromptRuntime()
    prompt.register("persona", 0, "You are PCC Harness.")
    cloud = RecordingCloud()
    models = ModelProviderRegistry()
    models.register("local", LocalEngineProvider(HostTestTransport(), url, "stories15M"))
    models.register("deepseek", DeepSeekSseProvider(cloud, "secret", "https://api.deepseek.com"))
    agent = AgentLoop(session, prompt, create_default_tools(), models,
                      AgentConfig("local", "stories15M", max_tokens=16))
    return agent, session, cloud


def turn_ends(session):
    return [event.reason for event in session.events if event.event_type == "turn/end"]


def test_agent_turn_refused_by_the_engine_makes_no_cloud_request():
    with ReplayServer([Answer(body=MODELS), Answer(status=400, body=AGENT_REFUSED)]) as server:
        agent, session, cloud = local_agent(server.url)
        with pytest.raises(ContextExceeded):
            agent.run_turn("Hi")
    assert turn_ends(session) == ["error"]
    assert cloud.calls == []
    body = json.loads(server.exchanges[1].body)
    assert body["model"] == "stories15M" and body["max_tokens"] == 16 and body["temperature"] == 0
    assert body["messages"][-1] == {"role": "user", "content": "Hi"}


def test_agent_turn_with_a_stopped_engine_makes_no_cloud_request():
    server = ReplayServer([])
    server.close()
    agent, session, cloud = local_agent(server.url)
    with pytest.raises(ModelUnavailable):
        agent.run_turn("Hi")
    assert turn_ends(session) == ["error"]
    assert cloud.calls == []
