import asyncio
from http import HTTPStatus

import pytest
from stand_ins import BOUNDARY, form
from starlette.exceptions import HTTPException
from starlette.requests import Request

from shannon_game.paid import upload
from shannon_game.paid.upload import MAX_BODY, MAX_FILES, read_corpus

TEXT = ("Plain text with an accent: café. " * 40).encode()


def received(body: bytes, length: int | None = None, *, delay: float = 0.0) -> list[str] | int:
    """What read_corpus makes of a body sent in chunks: its texts, or the status it refuses it with."""
    chunks = [body[start : start + 7001] for start in range(0, len(body), 7001)] or [b""]

    async def receive() -> dict[str, object]:
        await asyncio.sleep(delay)
        chunk = chunks.pop(0)
        return {"type": "http.request", "body": chunk, "more_body": bool(chunks)}

    request = Request({"type": "http", "method": "POST", "headers": []}, receive)
    try:
        return asyncio.run(read_corpus(request, len(body) if length is None else length, BOUNDARY))
    except HTTPException as refused:
        return refused.status_code


def test_each_file_is_a_text_exactly_as_written_without_a_byte_order_mark() -> None:
    assert received(form([("documents", "a.txt", b"\xef\xbb\xbf" + TEXT), ("documents", "b.md", TEXT)])) == [
        TEXT.decode(),
        TEXT.decode(),
    ]


@pytest.mark.parametrize(
    ("body", "texts"),
    [
        (form([("documents", f"{number}.txt", TEXT) for number in range(MAX_FILES)]), MAX_FILES),
        (form([("documents", "book.txt", b"a " * (3 * 1024**2 // 2))]), 1),  # a long book
    ],
)
def test_an_upload_holds_up_to_fifty_files_of_eight_megabytes_in_all(body: bytes, texts: int) -> None:
    got = received(body)
    assert isinstance(got, list)
    assert len(got) == texts


@pytest.mark.parametrize(
    ("body", "length", "status"),
    [
        (form([("documents", f"{number}.txt", TEXT) for number in range(MAX_FILES + 1)]), None, 413),
        (form([("documents", "big.txt", b"a" * MAX_BODY)])[: MAX_BODY + 1], MAX_BODY + 1, 413),
        (form([("documents", "a.txt", b"caf\xe9 in Latin-1")]), None, 400),  # not UTF-8
        (form([("documents", "a.bin", b"abc\x00def")]), None, 400),  # a NUL byte
        (
            form([("documents", "a.zip", b"PK\x03\x04\x14\x00\x00\x00\x08\x00" + bytes(range(256)))]),
            None,
            400,
        ),
        (form([("other", "a.txt", TEXT)]), None, 400),  # another field
        (
            b"--"
            + BOUNDARY
            + b'\r\nContent-Disposition: form-data; name="documents"\r\n\r\nhello\r\n--'
            + BOUNDARY
            + b"--\r\n",
            None,
            400,
        ),  # not a file
        (form([("documents", "a.txt", TEXT)], end=False), None, 400),  # cut short
        (form([("documents", "a.txt", TEXT)]), 10**6, 400),  # shorter than it said
        (form([("documents", "a.txt", TEXT)]), 100, 413),  # longer than it said
        (b"\x00\x01\x02 not a form at all", None, 400),
        (form([("documents", "x" * 3000 + ".txt", TEXT)]), None, 413),  # a header line too long
    ],
)
def test_anything_else_is_refused(body: bytes, length: int | None, status: int) -> None:
    assert received(body, length) == status


def test_an_upload_too_slow_is_refused(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(upload, "SECONDS", 0.05)
    assert (
        received(form([("documents", "a.txt", TEXT * 40)]), delay=0.02) == HTTPStatus.REQUEST_TIMEOUT
    )  # in eight chunks
