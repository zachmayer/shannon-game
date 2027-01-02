"""Answers: each closed model ranks each question's candidates. engine.py asks one question through the
lab's API, cache.py keeps the answers in outputs/answers/, and run.py asks every question left, within a
spending cap. This module holds what decides an answer besides the text, the candidates and the model."""

from dataclasses import dataclass
from typing import Any

from shannon_game.closed import Usage

ASKER_VERSION = 6  # bump when a change alters what models are asked, so every cached answer is redone
MAX_TOKENS = 4096  # the most a model may write for one answer, reasoning included
AGAIN = 2  # times a model is asked again after an answer that isn't a full ranking
# Part of every answer's cache key, so a change to it asks every question again.
ASKING = f"asker {ASKER_VERSION}, least reasoning, {MAX_TOKENS} output tokens, asked again {AGAIN} times"


@dataclass(frozen=True)
class Answer:
    ranking: list[str] | None  # the candidates, most likely first: None if the model gave no ranking
    error: str | None  # why there is no ranking
    requests: int  # API calls: more than one when the model was asked again
    usage: Usage
    messages: list[dict[str, Any]]  # all that was sent and all that came back, as Pydantic AI has it
