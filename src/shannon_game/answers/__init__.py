"""Answers: each closed model ranks each question's candidates. engine.py asks one question through the
lab's API, cache.py keeps the answers in outputs/answers/, and run.py asks every question left, within a
spending cap. This module holds what decides an answer besides the text, the candidates and the model."""

from dataclasses import dataclass, replace

from shannon_game.closed import ClosedModel, Usage
from shannon_game.questions import Question, by_document

ASKER_VERSION = 3  # bump when a change alters what models are asked, so every cached answer is redone
MAX_TOKENS = 4096  # the most a model may write for one answer, reasoning included
AGAIN = 2  # times a model is asked again after an answer that isn't a full ranking
# Part of every answer's cache key, so a change to it asks every question again.
ASKING = f"asker {ASKER_VERSION}, least reasoning, {MAX_TOKENS} output tokens, asked again {AGAIN} times"
EVERY = 5  # the no-document control asks every fifth question of a document


@dataclass(frozen=True)
class Answer:
    ranking: list[str] | None  # the question's words, most likely first: None if the model gave no ranking
    error: str | None  # why there is no ranking
    requests: int  # API calls: more than one when the model was asked again
    usage: Usage


def control(model: ClosedModel) -> ClosedModel:
    """The model as the no-document control asks it: under a name of its own, so its answers without the
    text are kept in files of their own and never read as its answers."""
    return replace(model, name=f"{model.name}.no-document")


def control_questions(questions: list[Question]) -> list[Question]:
    """The questions the no-document control asks, in the text's order."""
    return [question for listed in by_document(questions).values() for question in listed[::EVERY]]
