"""The local route over pcc-gateway's HTTP/1 client.

The host tests run the gateway client in CPython on ``PySocketModel``. The
pcc gate compiles the route, the transport and the client with host pcc and
runs them on the platform socket ABI. Both talk to the labeled replay server
of ``loopback_engine`` on 127.0.0.1.
"""

import os
import subprocess
import sys
import threading
from pathlib import Path

import pytest

pytest.importorskip("pcc_gateway")

from harness.engine_transport import GatewayEngineTransport, complete_utf8
from harness.model_runtime import (
    ContextExceeded,
    EngineRefused,
    LocalEngineProvider,
    ModelUnavailable,
)
from harness.tool_runtime import Cancellation, OperationCancelled

from loopback_engine import Answer, PySocketModel, ReplayServer
from test_local_engine_route import (
    AGENT_REFUSED,
    MODELS,
    STORY_EVENTS,
    STORY_TEXT,
    TEMPERATURE_REFUSED,
    agent_request,
    story_request,
)


ROOT = Path(__file__).resolve().parents[1]


def route(url, **options):
    sockets = PySocketModel()
    transport = GatewayEngineTransport(socket_transport=sockets, **options)
    return sockets, LocalEngineProvider(transport, url, "stories15M")


@pytest.mark.parametrize("data,cut", [
    (b"abc", 3), ("é".encode(), 2), ("é".encode()[:1], 0), ("a€".encode()[:3], 1),
    ("😀".encode()[:3], 0), ("😀".encode(), 4), (b"", 0),
])
def test_text_is_sent_once_its_utf8_is_complete(data, cut):
    assert complete_utf8(data) == cut


def test_story_and_refusals_through_the_gateway_client():
    answers = [Answer(body=MODELS), Answer(events=STORY_EVENTS),
               Answer(status=400, body=AGENT_REFUSED), Answer(status=400, body=TEMPERATURE_REFUSED)]
    with ReplayServer(answers) as server:
        sockets, provider = route(server.url.replace("127.0.0.1", "localhost"))
        result = provider.complete(story_request())
        with pytest.raises(ContextExceeded):
            provider.complete(agent_request())
        with pytest.raises(EngineRefused) as refused:
            provider.complete(story_request(temperature=0.7))
    assert server.errors == []
    assert result.text == STORY_TEXT and result.stop_reason == "length"
    assert (result.input_tokens, result.output_tokens) == (5, 12)
    assert refused.value.engine_code == "unsupported"
    assert sockets.closed == 4 and sockets.sockets == {}


def test_stopped_and_lost_engines_are_unavailable():
    server = ReplayServer([])
    server.close()
    sockets, provider = route(server.url)
    with pytest.raises(ModelUnavailable):
        provider.complete(story_request())
    with ReplayServer([Answer(body=MODELS), Answer(events=STORY_EVENTS, cut_after=3)]) as server:
        sockets, provider = route(server.url)
        with pytest.raises(ModelUnavailable, match="closed during the response"):
            provider.complete(story_request())
    assert sockets.sockets == {}


def test_cancellation_reaches_a_blocked_read():
    cancellation = Cancellation()
    with ReplayServer([Answer(body=MODELS), Answer(events=STORY_EVENTS, pace=5.0)]) as server:
        sockets, provider = route(server.url)
        timer = threading.Timer(0.3, cancellation.cancel, ["user stopped"])
        timer.start()
        with pytest.raises(OperationCancelled, match="user stopped"):
            provider.complete(story_request(cancellation=cancellation))
        stream = server.exchanges[1]
        assert stream.done.wait(5)
    assert stream.peer_closed and stream.written == 1
    assert sockets.sockets == {}


PROGRAM = '''\
from harness.engine_transport import GatewayEngineTransport
from harness.model_runtime import LocalEngineProvider, ModelMessage, ModelRequest, ModelRouteError
from harness.tool_runtime import Cancellation, OperationCancelled, ToolSchema

LONG = "The little dog ran to the park and played with a red ball. " * 30


def story(temperature=0.0, cancellation=None, on_chunk=None):
    return ModelRequest("local", "stories15M", "", [ModelMessage("user", "Once upon a time")], [], 12,
                        temperature, cancellation, on_chunk)


class Stopper:
    def __init__(self, cancellation) -> None:
        self.cancellation = cancellation
        self.seen = []

    def on_chunk(self, chunk) -> None:
        if chunk.kind == "text":
            self.seen.append(chunk.text)
            if len(self.seen) == 2:
                self.cancellation.cancel("user stopped")


def main() -> None:
    provider = LocalEngineProvider(GatewayEngineTransport(), "{url}", "stories15M")
    result = provider.complete(story())
    print("story", repr(result.text), result.stop_reason, result.input_tokens, result.output_tokens,
          result.engine.revision)
    tool = ToolSchema("read_file", "Read a file of the workspace",
                      {{"type": "object", "properties": {{"path": {{"type": "string"}}}}, "required": ["path"]}})
    try:
        provider.complete(ModelRequest("local", "stories15M", LONG, [ModelMessage("user", "Hi")], [tool], 16))
    except ModelRouteError as error:
        print("agent", error.code, error.message)
    try:
        provider.complete(story(0.7))
    except ModelRouteError as error:
        print("hot", error.code, error.engine_code)
    try:
        provider.complete(story())
    except ModelRouteError as error:
        print("lost", error.code, provider.limits is None)
    cancellation = Cancellation()
    stopper = Stopper(cancellation)
    try:
        provider.complete(story(0.0, cancellation, stopper.on_chunk))
    except OperationCancelled as error:
        print("cancelled", str(error), stopper.seen)
    stopped = LocalEngineProvider(GatewayEngineTransport(), "{stopped}", "stories15M")
    try:
        stopped.complete(story())
    except ModelRouteError as error:
        print("stopped", error.code)


main()
'''

EXPECTED = (
    "story ', there was a little girl named Lily. She loved' length 5 12 pcc-llm-engine-1\n"
    "agent context-exceeded This model's maximum context length is 256 tokens. However, you "
    "requested 482 tokens (466 in the messages, 16 in the completion).\n"
    "hot engine-refused unsupported\n"
    "lost model-unavailable True\n"
    "cancelled operation cancelled: user stopped [',', ' there']\n"
    "stopped model-unavailable\n"
)


@pytest.mark.pcc_gate
def test_local_route_compiled_by_pcc_over_loopback(tmp_path):
    pytest.importorskip("pcc")
    import pcc_gateway

    stopped = ReplayServer([])
    stopped.close()
    answers = [
        Answer(body=MODELS), Answer(events=STORY_EVENTS), Answer(status=400, body=AGENT_REFUSED),
        Answer(status=400, body=TEMPERATURE_REFUSED), Answer(events=STORY_EVENTS, cut_after=3),
        Answer(body=MODELS), Answer(events=STORY_EVENTS, pace=0.5),
    ]
    source = tmp_path / "route.py"
    binary = tmp_path / "route"
    site = os.pathsep.join([str(ROOT), str(Path(pcc_gateway.__file__).resolve().parents[1])])
    with ReplayServer(answers) as server:
        source.write_text(PROGRAM.format(url=server.url, stopped=stopped.url))
        compiled = subprocess.run(
            [sys.executable, "-m", "pcc", "--backend=self", str(source), "-o", str(binary)],
            capture_output=True, text=True, cwd=tmp_path, timeout=900,
            env=dict(os.environ, PCC_NO_AUTO_PCC1="1", PCC_RUNTIME_BUILD="owned", PCC_PACKAGE_SITE=site),
        )
        assert compiled.returncode == 0, compiled.stdout + compiled.stderr
        native = subprocess.run([str(binary)], capture_output=True, text=True, cwd=tmp_path, timeout=60)
        assert server.exchanges[-1].done.wait(10)
    assert (native.returncode, native.stderr) == (0, ""), native.stdout + native.stderr
    assert native.stdout == EXPECTED
    assert server.errors == []
    assert server.exchanges[-1].peer_closed and server.exchanges[-1].written < len(STORY_EVENTS)
