"""A deterministic loopback test server and a host-test HTTP transport.

Both are test-only.

``ReplayServer`` is not an engine. It answers on ``127.0.0.1`` with bytes
that pcc-llm's engine wrote, recorded in ``fixtures/local_engine`` from
pcc-llm b1bd899's stories15M chat gate (host pcc0, self backend, Metal on
Apple M1 Pro). It never counts tokens or decides whether a prompt fits: each
answer is the engine's recorded answer to the same request. Streams are sent
with chunked transfer encoding, one event per chunk.

``HostTestTransport`` speaks HTTP with CPython's ``http.client``.
``PySocketModel`` gives pcc-gateway's client CPython sockets with the
platform ABI's outcomes. The application's transport is
``harness.engine_transport``, pcc-gateway's client on the platform sockets.
"""

import codecs
import errno
import http.client
import select
import socket
import threading
import time

from harness.model_runtime import TransportStatus, TransportUnavailable


class Answer:
    """One scripted answer.

    ``events`` is a stream sent chunk by chunk, ``body`` a whole response.
    ``cut_after`` closes the connection after that many events, without the
    last chunk. ``pace`` waits that many seconds after each event for the
    client to close.
    """

    def __init__(self, status=200, body=b"", events=None, cut_after=-1, pace=0.0):
        self.status = status
        self.body = body
        self.events = events
        self.cut_after = cut_after
        self.pace = pace


class Exchange:
    def __init__(self, method, path, headers, body):
        self.method = method
        self.path = path
        self.headers = headers
        self.body = body
        self.written = 0
        self.peer_closed = False
        self.done = threading.Event()


def split_events(data: bytes):
    """The events of a server-sent stream, each with its blank line."""
    events = []
    for block in data.split(b"\n\n")[:-1]:
        events.append(block + b"\n\n")
    return events


class ReplayServer:
    def __init__(self, answers):
        self.answers = list(answers)
        self.exchanges = []
        self.listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.listener.bind(("127.0.0.1", 0))
        self.listener.listen(8)
        self.port = self.listener.getsockname()[1]
        self.url = "http://127.0.0.1:" + str(self.port) + "/v1"
        self.errors = []
        self.thread = threading.Thread(target=self._serve, daemon=True)
        self.thread.start()

    def close(self):
        self.listener.close()
        self.thread.join(5)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
        return False

    def _serve(self):
        while True:
            try:
                conn, _ = self.listener.accept()
            except OSError:
                return
            try:
                self._answer(conn)
            except Exception as error:  # surfaced by the test, not swallowed
                self.errors.append(error)
            finally:
                conn.close()
                if len(self.exchanges) > 0:
                    self.exchanges[-1].done.set()

    def _answer(self, conn):
        data = b""
        while b"\r\n\r\n" not in data:
            piece = conn.recv(65536)
            if piece == b"":
                return
            data += piece
        head, _, body = data.partition(b"\r\n\r\n")
        lines = head.decode("latin-1").split("\r\n")
        method, path, _ = lines[0].split(" ")
        headers = {}
        for line in lines[1:]:
            name, _, value = line.partition(":")
            headers[name.strip().lower()] = value.strip()
        length = int(headers.get("content-length", "0"))
        while len(body) < length:
            piece = conn.recv(65536)
            if piece == b"":
                return
            body += piece
        exchange = Exchange(method, path, headers, body)
        self.exchanges.append(exchange)
        answer = self.answers.pop(0)
        if answer.events is None:
            conn.sendall(
                b"HTTP/1.1 " + str(answer.status).encode() + b" X\r\n"
                b"content-type: application/json\r\n"
                b"content-length: " + str(len(answer.body)).encode() + b"\r\n"
                b"connection: close\r\n\r\n" + answer.body
            )
            return
        conn.sendall(
            b"HTTP/1.1 200 OK\r\ncontent-type: text/event-stream\r\n"
            b"transfer-encoding: chunked\r\nconnection: close\r\n\r\n"
        )
        for event in answer.events:
            if exchange.written == answer.cut_after:
                return
            try:
                conn.sendall(format(len(event), "x").encode() + b"\r\n" + event + b"\r\n")
            except OSError:
                exchange.peer_closed = True
                return
            exchange.written += 1
            if answer.pace > 0 and _closed_within(conn, answer.pace):
                exchange.peer_closed = True
                return
        conn.sendall(b"0\r\n\r\n")
        _closed_within(conn, 5.0)


def _closed_within(conn, seconds: float) -> bool:
    """Whether the client closes the connection within ``seconds``."""
    deadline = time.monotonic() + seconds
    while True:
        left = deadline - time.monotonic()
        if left <= 0:
            return False
        readable, _, _ = select.select([conn], [], [], left)
        if readable:
            try:
                return conn.recv(1, socket.MSG_PEEK) == b""
            except OSError:
                return True


def _split_url(url: str):
    rest = url[len("http://"):]
    authority, _, path = rest.partition("/")
    host, _, port = authority.rpartition(":")
    return host.strip("[]"), int(port), "/" + path


class HostTestTransport:
    """The injected transport of ``LocalEngineProvider``, over ``http.client``."""

    def __init__(self, timeout=10.0):
        self.timeout = timeout
        self.closed = 0

    def _open(self, method, url, headers, body):
        host, port, path = _split_url(url)
        connection = http.client.HTTPConnection(host, port, timeout=self.timeout)
        try:
            connection.putrequest(method, path, skip_accept_encoding=True)
            for name, value in headers:
                connection.putheader(name, value)
            data = body.encode("utf-8") if body is not None else b""
            if body is not None:
                connection.putheader("content-length", str(len(data)))
            connection.endheaders(data if body is not None else None)
            response = connection.getresponse()
        except (OSError, http.client.HTTPException) as error:
            connection.close()
            raise TransportUnavailable(type(error).__name__ + ": " + str(error)) from None
        if response.status != 200:
            try:
                text = response.read().decode("utf-8", "replace")
            except (OSError, http.client.HTTPException) as error:
                connection.close()
                raise TransportUnavailable(type(error).__name__ + ": " + str(error)) from None
            connection.close()
            raise TransportStatus(response.status, text)
        return connection, response

    def get(self, url, headers, cancellation):
        connection, response = self._open("GET", url, headers, None)
        try:
            return response.read().decode("utf-8")
        except (OSError, http.client.HTTPException) as error:
            raise TransportUnavailable(type(error).__name__ + ": " + str(error)) from None
        finally:
            connection.close()

    def post_sse(self, url, headers, body, cancellation):
        connection, response = self._open("POST", url, headers, body)
        return _Pieces(self, connection, response)


class _Pieces:
    """The text of a streamed response; ``close`` closes the connection."""

    def __init__(self, transport, connection, response):
        self.transport = transport
        self.connection = connection
        self.response = response
        self.decoder = codecs.getincrementaldecoder("utf-8")()
        self.ended = False

    def __iter__(self):
        return self

    def __next__(self):
        while not self.ended:
            try:
                data = self.response.read1(65536)
            except (OSError, http.client.HTTPException) as error:
                self.close()
                raise TransportUnavailable(type(error).__name__ + ": " + str(error)) from None
            if data == b"":
                self.ended = True
                text = self.decoder.decode(b"", True)
            else:
                text = self.decoder.decode(data)
            if text != "":
                return text
        raise StopIteration

    def close(self):
        if self.connection is not None:
            self.response.close()
            self.connection.close()
            self.connection = None
            self.transport.closed += 1


class PySocketModel:
    """CPython sockets with the outcomes of pcc's platform socket ABI.

    Test-only: it stands in for pcc-gateway's ``BlockingSocketTransport``
    when the gateway client runs in CPython.
    """

    def __init__(self):
        self.sockets = {}
        self.closed = 0

    def now_ms(self):
        return int(time.monotonic() * 1000)

    def connect_start(self, address, port):
        family = socket.AF_INET6 if ":" in address else socket.AF_INET
        sock = socket.socket(family, socket.SOCK_STREAM)
        sock.setblocking(False)
        error = sock.connect_ex((address, port))
        fd = sock.fileno()
        self.sockets[fd] = sock
        if error == 0:
            return 3, fd
        if error in (errno.EINPROGRESS, errno.EWOULDBLOCK):
            return 1, fd
        return -error, fd

    def connect_observe(self, fd):
        sock = self.sockets[fd]
        _, writable, _ = select.select([], [sock], [], 0)
        if not writable:
            return 1
        error = sock.getsockopt(socket.SOL_SOCKET, socket.SO_ERROR)
        return 3 if error == 0 else -error

    def read(self, fd, limit):
        try:
            data = self.sockets[fd].recv(min(limit, 65536))
        except BlockingIOError:
            return 1, b""
        except OSError as error:
            return -error.errno, b""
        return (0, data) if data else (2, b"")

    def write(self, fd, data):
        try:
            count = self.sockets[fd].send(data)
        except BlockingIOError:
            return 1, 0
        except OSError as error:
            return -error.errno, 0
        return 0, count

    def wait(self, fd, events, timeout_ms):
        sock = self.sockets[fd]
        readers = [sock] if events & 1 else []
        writers = [sock] if events & 4 else []
        readable, writable, _ = select.select(readers, writers, [], timeout_ms / 1000)
        return 1 if readable or writable else 0

    def close(self, fd):
        self.sockets.pop(fd).close()
        self.closed += 1
        return 0
