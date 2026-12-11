"""An upload: its bytes on the wire in, its texts out. Nothing is unpacked, converted or saved, and nothing
touches a disk."""

from asyncio import timeout

from multipart import MultipartError, MultipartSegment, ParserLimitReached, PushMultipartParser
from starlette.exceptions import HTTPException
from starlette.requests import ClientDisconnect, Request

MAX_BODY = 8 * 1024**2
MAX_FILES = 50
FIELD = "documents"  # the form's file input
SECONDS = 60  # to send it


async def read_corpus(request: Request, length: int, boundary: bytes) -> list[str]:
    """The texts of the upload's files: each must decode as UTF-8 and hold no NUL byte. Call it only once the
    payment and the job slot are checked, and the declared length is at most MAX_BODY. HTTPException if the
    upload is anything else: 400, or 408 if it is too slow, or 413 if it is too big."""
    try:
        return texts(await received(request, length), length, boundary)
    except TimeoutError:
        raise HTTPException(408) from None
    except ParserLimitReached:
        raise HTTPException(413) from None
    except (MultipartError, UnicodeDecodeError, ClientDisconnect):
        raise HTTPException(400) from None


async def received(request: Request, length: int) -> bytearray:
    """The body, which must be as long as declared, within SECONDS."""
    body = bytearray()
    async with timeout(SECONDS):
        async for chunk in request.stream():
            if len(body) + len(chunk) > min(length, MAX_BODY):
                raise HTTPException(413)
            body.extend(chunk)
    if len(body) != length:
        raise HTTPException(400)
    return body


def texts(body: bytearray, length: int, boundary: bytes) -> list[str]:
    """The text of each file in the form, which has only files, in the one FIELD."""
    found: list[str] = []
    part = bytearray()
    with PushMultipartParser(
        boundary,
        content_length=length,
        strict=True,
        max_segment_count=MAX_FILES,
        max_segment_size=MAX_BODY,
        max_header_count=4,
        max_header_size=2048,
    ) as parser:
        for event in parser.parse(body):
            if isinstance(event, MultipartSegment):
                if event.name != FIELD or event.filename is None:
                    raise HTTPException(400)
            elif event is None:
                text = part.decode("utf-8-sig", errors="strict")
                if "\0" in text:
                    raise HTTPException(400)
                found.append(text)
                part.clear()
            else:
                part.extend(event)
    return found
