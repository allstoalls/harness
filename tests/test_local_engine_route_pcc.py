"""The local route compiled by host PCC behaves as it does in CPython.

The program drives ``LocalEngineProvider`` through an in-process replay
transport, without sockets, with the engine's recorded bytes split at odd
points. CPython's output of the same program is the expected output.
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.pcc_gate
pytest.importorskip("pcc")

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "local_engine"

PROGRAM = '''\
from harness.model_runtime import (
    LocalEngineProvider, ModelMessage, ModelRequest, ModelRouteError,
    TransportStatus, TransportUnavailable,
)
from harness.tool_runtime import Cancellation, OperationCancelled, ToolSchema

MODELS = {models!r}
STORY = {story!r}
AGENT_REFUSED = {agent_refused!r}
TEMP_REFUSED = {temp_refused!r}
LONG = "The little dog ran to the park and played with a red ball. " * 30


class Pieces:
    def __init__(self, text: str, size: int, cut: int) -> None:
        self.text = text
        self.size = size
        self.cut = cut
        self.at = 0
        self.reads = 0
        self.closed = 0

    def __iter__(self):
        return self

    def __next__(self) -> str:
        if self.cut >= 0 and self.at >= self.cut:
            raise TransportUnavailable("connection reset by peer")
        if self.at >= len(self.text):
            raise StopIteration
        piece = self.text[self.at:self.at + self.size]
        self.at += self.size
        self.reads += 1
        return piece

    def close(self) -> None:
        self.closed += 1


class Replay:
    def __init__(self, models, answers) -> None:
        self.models = models
        self.answers = answers
        self.calls = []
        self.streams = []

    def get(self, url, headers, cancellation):
        self.calls.append("GET " + url)
        if self.models is None:
            raise TransportUnavailable("connection refused")
        return self.models

    def post_sse(self, url, headers, body, cancellation):
        self.calls.append("POST " + url + " " + body)
        answer = self.answers.pop(0)
        if answer[0] == "status":
            raise TransportStatus(answer[1], answer[2])
        pieces = Pieces(answer[1], answer[2], answer[3])
        self.streams.append(pieces)
        return pieces


def story(temperature=0.0, cancellation=None, on_chunk=None):
    return ModelRequest("local", "stories15M", "", [ModelMessage("user", "Once upon a time")], [], 12,
                        temperature, cancellation, on_chunk)


def show_error(name, error) -> None:
    print(name, error.code, error.message)


def main() -> None:
    url = "http://127.0.0.1:8080/v1"
    sizes = [1, 7, 64, 5000]
    i = 0
    while i < len(sizes):
        replay = Replay(MODELS, [["stream", STORY, sizes[i], -1]])
        provider = LocalEngineProvider(replay, url, "stories15M")
        result = provider.complete(story())
        print("story", sizes[i], repr(result.text), result.stop_reason, result.input_tokens,
              result.output_tokens, len(result.chunks), replay.streams[0].closed)
        i += 1
    limits = provider.limits
    print("limits", limits.context_window, limits.max_output_tokens, limits.revision, limits.owner)
    print("fingerprint", limits.fingerprint)
    print("calls", replay.calls[0])
    print("body", replay.calls[1])

    tool = ToolSchema("read_file", "Read a file of the workspace",
                      {{"type": "object", "properties": {{"path": {{"type": "string"}}}}, "required": ["path"]}})
    replay = Replay(MODELS, [["status", 400, AGENT_REFUSED], ["status", 400, TEMP_REFUSED]])
    provider = LocalEngineProvider(replay, url, "stories15M")
    try:
        provider.complete(ModelRequest("local", "stories15M", LONG, [ModelMessage("user", "Hi")], [tool], 16))
    except ModelRouteError as error:
        show_error("agent", error)
    try:
        provider.complete(story(0.7))
    except ModelRouteError as error:
        show_error("hot", error)
        print("engine code", error.status, error.engine_code)
    print("agent body", len(replay.calls[1]))

    provider = LocalEngineProvider(Replay(None, []), url, "stories15M")
    try:
        provider.complete(story())
    except ModelRouteError as error:
        show_error("stopped", error)

    replay = Replay(MODELS, [["stream", STORY, 100, 700]])
    provider = LocalEngineProvider(replay, url, "stories15M")
    try:
        provider.complete(story())
    except ModelRouteError as error:
        show_error("lost", error)
    print("lost closed", replay.streams[0].closed, provider.limits is None)

    replay = Replay(MODELS.replace("pcc-llm-engine-1", "pcc-llm-engine-0"), [["stream", STORY, 64, -1]])
    provider = LocalEngineProvider(replay, url, "stories15M")
    try:
        provider.complete(story())
    except ModelRouteError as error:
        print("changed", error.code)

    cancellation = Cancellation()
    seen = []

    def on_chunk(chunk) -> None:
        if chunk.kind == "text":
            seen.append(chunk.text)
            if len(seen) == 2:
                cancellation.cancel("user stopped")

    replay = Replay(MODELS, [["stream", STORY, 300, -1]])
    provider = LocalEngineProvider(replay, url, "stories15M")
    try:
        provider.complete(story(0.0, cancellation, on_chunk))
    except OperationCancelled as error:
        print("cancelled", str(error))
    stream = replay.streams[0]
    print("cancel", seen, stream.reads, stream.at < len(STORY), stream.closed)

    try:
        LocalEngineProvider(Replay(MODELS, []), "http://10.0.0.2:8080/v1", "stories15M")
    except ValueError as error:
        print("refused url", str(error))


main()
'''


@pytest.mark.xfail(
    strict=True,
    reason="pcc: isinstance(x, dict) is False for a local assigned a dict on one "
    "path and None on another, so engine_refusal loses the engine's code (pcc 8a0fdfcc)",
)
def test_local_route_compiled_by_pcc_matches_cpython(tmp_path):
    source = tmp_path / "route.py"
    source.write_text(PROGRAM.format(
        models=(FIXTURES / "models.json").read_text(),
        story=(FIXTURES / "story.sse").read_text(),
        agent_refused=(FIXTURES / "agent-refused.json").read_text(),
        temp_refused=(FIXTURES / "temperature-refused.json").read_text(),
    ))
    expected = subprocess.run(
        [sys.executable, str(source)], capture_output=True, text=True, cwd=tmp_path,
        env=dict(os.environ, PYTHONPATH=str(ROOT)), timeout=60,
    )
    assert expected.returncode == 0, expected.stderr
    assert "agent context-exceeded" in expected.stdout
    binary = tmp_path / "route"
    env = dict(os.environ, PCC_NO_AUTO_PCC1="1", PCC_RUNTIME_BUILD="owned", PCC_PACKAGE_SITE=str(ROOT))
    compiled = subprocess.run(
        [sys.executable, "-m", "pcc", "--backend=self", str(source), "-o", str(binary)],
        capture_output=True, text=True, cwd=tmp_path, env=env, timeout=900,
    )
    assert compiled.returncode == 0, compiled.stdout + compiled.stderr
    native = subprocess.run([str(binary)], capture_output=True, text=True, cwd=tmp_path, timeout=60)
    assert native.returncode == 0 and native.stderr == "", native.stderr
    assert native.stdout == expected.stdout
