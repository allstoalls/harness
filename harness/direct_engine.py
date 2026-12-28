"""Use a caller-owned pcc-llm engine in the same process as Harness."""

from threading import Lock
from time import time

from .model_runtime import (
    ContextExceeded, EngineRefused, ModelRouteError, ModelUnavailable,
    SseDecoder, assemble_chunks, encode_request, parse_engine_models,
    accept_engine_events,
)


class InProcessEngineProvider:
    """One model, one borrowed engine and one active sequence.

    The engine owner opens weights and closes the engine after unregistering
    this route. No network transport or credentials are involved.
    """

    def __init__(self, engine, model: str) -> None:
        if not model:
            raise ValueError("local model id must not be empty")
        self.engine = engine
        self.model = model
        self._busy = Lock()
        self._call = 0

    def complete(self, request):
        if request.cancellation is not None:
            request.cancellation.require_active()
        if request.model != self.model or self.engine is None:
            raise ModelUnavailable("the requested in-process model is unavailable")
        if not self._busy.acquire(blocking=False):
            raise ModelRouteError("engine-busy", "the in-process engine is decoding another sequence")
        try:
            return self._run(request)
        finally:
            self._busy.release()

    def _run(self, request):
        try:
            from pcc_llm.chat import ChatError
            from pcc_llm.chat_engine import chat_models, chat_open, chat_stream
            from pcc_llm.engine import PrefillCancelled, NoTokenizer
        except ImportError:
            raise ModelUnavailable("the in-process inference runtime is unavailable") from None

        cancellation = request.cancellation

        def cancelled():
            return cancellation is not None and cancellation.cancelled

        try:
            metadata = chat_models(self.engine, self.model)
        except (ValueError, OSError):
            raise ModelUnavailable("the in-process engine is unavailable") from None
        identity = parse_engine_models(metadata.decode("utf-8"), self.model)
        decoder = SseDecoder()
        chunks = []
        done = False

        def write(data):
            nonlocal done
            start = len(chunks)
            done = accept_engine_events(decoder.feed(data.decode("utf-8")), chunks, identity)
            for chunk in chunks[start:]:
                request.publish_chunk(chunk)

        # The engine writes complete UTF-8 events directly to the callback.
        # chat_stream owns sequence release even when a subscriber raises.
        self._call += 1
        created = int(time())
        call_id = "local-" + str(self._call)
        try:
            opened = chat_open(self.engine, self.model, encode_request(request).encode("utf-8"), cancelled)
        except PrefillCancelled:
            if cancellation is not None:
                cancellation.require_active()
            raise ModelUnavailable("prefill was interrupted") from None
        except NoTokenizer:
            raise ModelUnavailable("the local model lacks a tokenizer") from None
        except ChatError as exc:
            if exc.code == "context_length_exceeded":
                raise ContextExceeded(exc.message) from None
            raise EngineRefused(exc.status, exc.code, exc.message) from None
        chat_stream(self.engine, opened, call_id, created, write, cancelled)
        if cancellation is not None:
            cancellation.require_active()
        if not done:
            raise ModelRouteError("engine-protocol", "the local sequence ended without completion")
        result = assemble_chunks(chunks)
        result.engine = identity
        return result
