"""Gemma's samples, on a GPU: POST /sample with the text before each of some places returns what Gemma writes
at each, SAMPLES_PER_CUT times. Modal's proxy lets in only requests with the workspace's proxy token: the
site's. The model is loaded once, and samples one request at a time."""

import asyncio
import json
import threading
from collections.abc import Callable
from dataclasses import asdict
from typing import Any

from starlette.applications import Starlette
from starlette.exceptions import HTTPException
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route

from shannon_game.paid import web
from shannon_game.samples import Cuts, Sample

MOST_WINDOWS = 64
MOST_WINDOW = 100_000  # characters
MOST_BODY = 4 * MOST_WINDOWS * MOST_WINDOW + 1024  # a character is at most four bytes of UTF-8

# The loaded model: for each document, its samples at each of its cuts.
Continuations = Callable[[list[Cuts]], list[list[list[Sample]]]]


def windows(data: Any) -> list[str]:  # noqa: ANN401 -- parsed JSON, checked here
    """The texts a request sends. HTTPException 400 for anything else."""
    if not (
        isinstance(data, dict)
        and set(data) == {"windows"}
        and isinstance(data["windows"], list)
        and 0 < len(data["windows"]) <= MOST_WINDOWS
        and all(isinstance(window, str) and 0 < len(window) <= MOST_WINDOW for window in data["windows"])
    ):
        raise HTTPException(400)
    return data["windows"]


def make_app(continuations: Continuations) -> Starlette:
    """The app, around the loaded model."""
    lock = threading.Lock()  # one batch on the GPU at a time

    def sampled(texts: list[str]) -> list[list[Sample]]:
        with lock:
            return [samples for (samples,) in continuations([(text, [len(text)]) for text in texts])]

    async def sample(request: Request) -> JSONResponse:
        """{"samples": for each window, Gemma's samples after its last character}."""
        try:
            data = json.loads(await web.body(request, MOST_BODY))
        except json.JSONDecodeError:
            raise HTTPException(400) from None
        drawn = await asyncio.to_thread(sampled, windows(data))
        return JSONResponse({"samples": [[asdict(sample) for sample in listed] for listed in drawn]})

    return Starlette(routes=[Route("/sample", sample, methods=["POST"])])
