"""What the service's three web apps share: bounded bodies, headers that keep a page to itself, errors logged
by their type alone, and a server in a thread of the Modal container."""

import asyncio
import logging
import re
import threading

import uvicorn
from starlette.exceptions import HTTPException
from starlette.requests import Request
from starlette.types import ASGIApp, Message, Receive, Scope, Send

LOG = logging.getLogger("shannon_game.paid")
PORT = 8000  # Modal's default for a Server
SECONDS = 60  # to send a body
LENGTH = re.compile(r"[0-9]{1,10}")
# A page loads nothing from elsewhere, runs no script, sends no referrer, and can't be framed.
HEADERS = [
    (
        b"content-security-policy",
        b"default-src 'none'; img-src 'self'; style-src 'unsafe-inline'; form-action 'self'; "
        b"frame-ancestors 'none'; base-uri 'none'",
    ),
    (b"referrer-policy", b"no-referrer"),
    (b"x-content-type-options", b"nosniff"),
]


class Hardened:
    """An app whose every response carries HEADERS, and whose errors are logged by their type alone, since a
    message may quote a customer's text. The client gets a bare 500."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        started = False

        async def sending(message: Message) -> None:
            nonlocal started
            if message["type"] == "http.response.start":
                started = True
                message = {**message, "headers": [*message.get("headers", []), *HEADERS]}
            await send(message)

        try:
            await self.app(scope, receive, sending)
        except Exception as error:  # noqa: BLE001 -- logged by its type alone; the client is told it failed
            LOG.error("%s at %s", type(error).__name__, scope["path"])  # noqa: TRY400 -- no traceback, no query
            if not started:
                headers = [(b"content-type", b"text/plain; charset=utf-8"), *HEADERS]
                await send({"type": "http.response.start", "status": 500, "headers": headers})
                await send({"type": "http.response.body", "body": b"Something went wrong.\n"})


def declared_length(request: Request, most: int) -> int:
    """The body's length, as its one Content-Length says. HTTPException if it has none, or more than one, or
    says more than `most` bytes, or the body is encoded: nothing is decompressed."""
    lengths = request.headers.getlist("content-length")
    if len(lengths) != 1 or not LENGTH.fullmatch(lengths[0]):
        raise HTTPException(411)
    if int(lengths[0]) > most:
        raise HTTPException(413)
    if "content-encoding" in request.headers:
        raise HTTPException(415)
    return int(lengths[0])


async def body(request: Request, most: int) -> bytes:
    """The request's body, of at most `most` bytes, sent within SECONDS. HTTPException otherwise."""
    length = declared_length(request, most)
    read = bytearray()
    try:
        async with asyncio.timeout(SECONDS):
            async for chunk in request.stream():
                read.extend(chunk)
                if len(read) > length:
                    raise HTTPException(400)
    except TimeoutError:
        raise HTTPException(408) from None
    if len(read) != length:
        raise HTTPException(400)
    return bytes(read)


def serve(app: ASGIApp) -> None:
    """Serve the app on PORT from a thread, with no access log: a page's address holds a session's ID."""
    config = uvicorn.Config(
        Hardened(app),
        host="0.0.0.0",  # noqa: S104 -- Modal's proxy reaches the container from outside it
        port=PORT,
        access_log=False,
        log_level="warning",
        server_header=False,
    )
    threading.Thread(target=uvicorn.Server(config).run, daemon=True).start()
