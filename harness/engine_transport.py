"""The local route's transport: pcc-gateway's HTTP/1 client on loopback.

pcc-gateway owns HTTP. ``GatewayEngineTransport`` gives ``LocalEngineProvider``
the transport it takes: text in and out, ``TransportStatus`` for a status other
than 200, ``TransportUnavailable`` for an engine that is stopped or lost, and
``OperationCancelled`` when the request's cancellation is set while the client
waits. The client blocks its calling thread while it waits, so the route runs
on a thread that is not a virtual-thread carrier.
"""

from pcc_gateway.client_http1 import Http1Client, HttpClientCancelled, HttpClientUnavailable
from pcc_gateway.proxy_http1 import ProxyProtocolError

from .model_runtime import ModelRouteError, TransportStatus, TransportUnavailable
from .tool_runtime import OperationCancelled


def _endpoint(url: str):
    """``(address, port, path)`` of a URL the route has checked as loopback."""
    rest = url[len("http://"):]
    slash = rest.find("/")
    authority = rest[:slash]
    path = rest[slash:]
    colon = authority.rfind(":")
    host = authority[:colon]
    port = int(authority[colon + 1:])
    if host == "localhost":
        host = "127.0.0.1"
    elif host.startswith("[") and host.endswith("]"):
        host = host[1:len(host) - 1]
    return host, port, path


def complete_utf8(data: bytes) -> int:
    """The length of the longest prefix of ``data`` that does not end inside
    a UTF-8 sequence."""
    end = len(data)
    back = 1
    while back <= 3 and back <= end:
        byte = data[end - back]
        if byte < 0x80:
            return end
        if byte >= 0xC0:
            need = 2
            if byte >= 0xF0:
                need = 4
            elif byte >= 0xE0:
                need = 3
            if back < need:
                return end - back
            return end
        back += 1
    return end


class _Stop:
    def __init__(self, cancellation) -> None:
        self.cancellation = cancellation

    def stopped(self) -> bool:
        return self.cancellation is not None and self.cancellation.cancelled


def _cancelled(cancellation) -> OperationCancelled:
    reason = "" if cancellation is None else cancellation.reason
    return OperationCancelled("operation cancelled: " + reason)


def _protocol(error: ProxyProtocolError) -> ModelRouteError:
    return ModelRouteError("engine-protocol", "the local engine broke HTTP: " + str(error))


class EngineStream:
    """The text of a streamed response; ``close`` closes the connection."""

    def __init__(self, response, cancellation) -> None:
        self.response = response
        self.cancellation = cancellation
        self.pending = b""
        self.ended = False

    def __iter__(self):
        return self

    def __next__(self) -> str:
        while not self.ended:
            try:
                data = self.response.read()
            except HttpClientUnavailable as error:
                raise TransportUnavailable(str(error)) from None
            except HttpClientCancelled:
                raise _cancelled(self.cancellation) from None
            except ProxyProtocolError as error:
                raise _protocol(error) from None
            if len(data) == 0:
                self.ended = True
                text = self.pending.decode("utf-8", "replace")
                self.pending = b""
            else:
                data = self.pending + data
                cut = complete_utf8(data)
                text = data[:cut].decode("utf-8", "replace")
                self.pending = data[cut:]
            if len(text) > 0:
                return text
        raise StopIteration

    def close(self) -> None:
        self.response.close()


class GatewayEngineTransport:
    """The injected transport of ``LocalEngineProvider``, over pcc-gateway."""

    def __init__(self, idle_timeout_ms: int = 120000, connect_timeout_ms: int = 5000, socket_transport=None) -> None:
        self.idle_timeout_ms = idle_timeout_ms
        self.connect_timeout_ms = connect_timeout_ms
        self.socket_transport = socket_transport

    def _open(self, method: str, url: str, headers, body: bytes, cancellation):
        host, port, path = _endpoint(url)
        client = Http1Client(
            host, port, self.idle_timeout_ms, self.connect_timeout_ms, self.socket_transport
        )
        try:
            response = client.request(method, path, headers, body, _Stop(cancellation).stopped)
        except HttpClientUnavailable as error:
            raise TransportUnavailable(str(error)) from None
        except HttpClientCancelled:
            raise _cancelled(cancellation) from None
        except ProxyProtocolError as error:
            raise _protocol(error) from None
        if response.status != 200:
            try:
                text = response.read_all().decode("utf-8", "replace")
            except HttpClientUnavailable as error:
                raise TransportUnavailable(str(error)) from None
            except HttpClientCancelled:
                raise _cancelled(cancellation) from None
            except ProxyProtocolError as error:
                raise _protocol(error) from None
            finally:
                response.close()
            raise TransportStatus(response.status, text)
        return response

    def get(self, url: str, headers, cancellation) -> str:
        response = self._open("GET", url, headers, b"", cancellation)
        text = ""
        for piece in EngineStream(response, cancellation):
            text += piece
        return text

    def post_sse(self, url: str, headers, body: str, cancellation):
        response = self._open("POST", url, headers, body.encode("utf-8"), cancellation)
        return EngineStream(response, cancellation)
