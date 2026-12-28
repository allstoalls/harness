"""Model routing through the real pcc-llm protocol and a deterministic test engine."""
import json
import socket

import pytest

from harness.direct_engine import InProcessEngineProvider
from harness.harness_runtime import HarnessRuntime
from harness.model_runtime import (
    ContextExceeded, DeepSeekSseProvider, ModelMessage, ModelRequest,
    ModelRouteError, ModelUnavailable,
)
from harness.tool_runtime import Cancellation, OperationCancelled


class TestTransport:
    """Recording remote endpoint, with no socket or real credential."""
    __test__ = False

    def __init__(self):
        self.urls = []

    def post_sse(self, url, headers, body, cancellation):
        self.urls.append(url)
        assert json.loads(body)["model"] == "cloud"
        yield 'data: {"choices":[{"delta":{"content":"remote"},"finish_reason":"stop"}]}\n\n'
        yield 'data: [DONE]\n\n'


@pytest.fixture
def engine():
    api = pytest.importorskip("pcc_llm.engine")
    from pcc_llm.llama2c_tokenizer import Tokenizer
    from pcc_llm.trace import Identity

    class ByteEngine:
        owner = "deterministic-test"
        releases = 0
        closed = False
        _tokenizer = Tokenizer([b"?", b"<s>", b"</s>"] +
                               [b"<0x%02X>" % i for i in range(256)] + [b" "], [0.] * 260, 6)

        def _check_open(self):
            if self.closed:
                raise ValueError("closed")

        def chat_template(self):
            return None

        def limits(self):
            self._check_open()
            return api.Limits(8192, 8191, 1)

        def identity(self):
            return Identity("1" * 64, "2" * 64, "test-only")

        def prefill(self, tokens, max_tokens, cancel):
            if len(tokens) + max_tokens > 8192:
                raise api.ContextExceeded(len(tokens), max_tokens, 8192)
            self.answer = iter("local 🌎".encode())

        def decode(self, sampling, allowed):
            token = next(self.answer, None)
            return None if token is None else token + 3

        def cancel(self):
            self.releases += 1

    return ByteEngine()


def request(**options):
    return ModelRequest("local", "test", "", [ModelMessage("user", "hi")], [], **options)


def test_agent_dispatches_without_loopback_or_implicit_cloud_fallback(engine, monkeypatch):
    def offline(*args, **kwargs):
        pytest.fail("unexpected socket")
    monkeypatch.setattr(socket, "socket", offline)
    rt = HarnessRuntime()
    remote = TestTransport()
    rt.models.register("local", InProcessEngineProvider(engine, "test"))
    rt.models.register("remote", DeepSeekSseProvider(remote, "sample", "https://api.deepseek.com"))
    rt.select_model("local", "test")
    assert rt.agent.run_turn("hi") == "local 🌎"
    assert rt.settings.describe(True)[0]["value"]["provider"] == "local"
    with pytest.raises(ContextExceeded):
        rt.models.complete(request(max_tokens=8192))
    engine.closed = True
    with pytest.raises(ModelUnavailable):
        rt.models.complete(request())
    assert remote.urls == []
    rt.new_session("remote-example")
    rt.select_model("remote", "cloud")
    assert rt.agent.run_turn("hello") == "remote"
    assert remote.urls == ["https://api.deepseek.com/chat/completions"]


def test_cancellation_releases_the_single_sequence_then_allows_retry(engine):
    provider = InProcessEngineProvider(engine, "test")
    cancellation = Cancellation()
    def stop(chunk):
        with pytest.raises(ModelRouteError) as blocked:
            provider.complete(request())
        assert blocked.value.code == "engine-busy"
        cancellation.cancel("stop")
    with pytest.raises(OperationCancelled):
        provider.complete(request(cancellation=cancellation, on_chunk=stop))
    assert engine.releases == 1
    chunks = []
    reply = provider.complete(request(on_chunk=chunks.append))
    assert reply.engine.revision == "test-only"
    assert reply.text == "local 🌎"
    assert chunks == reply.chunks
    assert reply.output_tokens == len(reply.text.encode())
    assert engine.releases == 2


def test_selection_rejects_unavailable_models_and_mid_turn_switches():
    runtime = HarnessRuntime()
    runtime.models.register("local", InProcessEngineProvider(None, "test"))
    with pytest.raises(ValueError):
        runtime.select_model("local", "other")
    with pytest.raises(ModelUnavailable):
        runtime.models.complete(request())
    with pytest.raises(KeyError):
        runtime.select_model("missing", "cloud")
    runtime.session.start_turn()
    with pytest.raises(RuntimeError):
        runtime.select_model("local", "test")
    assert runtime.config.provider == "deterministic"
