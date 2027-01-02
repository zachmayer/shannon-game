"""outputs/answers/: one JSON file per (document, model) pair, holding the model's answer to each of the
document's questions. An answer is current until the document's text, the question's candidates, the
model's API name or ASKING changes."""

import json
from collections import Counter
from collections.abc import Iterable
from dataclasses import asdict
from pathlib import Path
from typing import Any

from shannon_game import atomic
from shannon_game.answers import ASKING, Answer
from shannon_game.closed import ClosedModel, Usage
from shannon_game.month import Document
from shannon_game.questions import Question, by_document

ANSWERS = Path("outputs/answers")
REFUSED = "ContentFilterError"  # how the error of an answer that a lab's safety filter stopped begins


def path(doc_id: str, model_name: str) -> Path:
    return ANSWERS / doc_id / f"{model_name}.json"


def read(model: ClosedModel, document: Document) -> dict[str, Any]:
    """The pair's saved answers, by their question's cut: none if they are about another text, or were asked
    of another model or another way."""
    file = path(document.doc_id, model.name)
    if not file.exists():
        return {}
    record = json.loads(file.read_text())
    if (record["text_sha256"], record["api"], record["asking"]) != (document.sha256, model.api, ASKING):
        return {}
    return record["answers"]


def stale(model: ClosedModel, documents: Iterable[Document]) -> list[Path]:
    """The model's files that hold answers about another text, or asked another way: saving a new answer
    replaces what such a file holds."""
    return [
        file
        for document in documents
        if (file := path(document.doc_id, model.name)).exists() and not read(model, document)
    ]


def cached(
    model: ClosedModel, documents: dict[str, Document], questions: list[Question]
) -> dict[Question, Answer]:
    """The model's current answers to the questions: each document's in the text's order."""
    answers = {}
    for doc_id, listed in by_document(questions).items():
        record = read(model, documents[doc_id])
        for question in listed:
            saved = record.get(str(question.cut))
            if saved is not None and saved["candidates"] == question.shown:
                answers[question] = Answer(
                    saved["ranking"],
                    saved["error"] or None,  # a file's error is "" where there is a ranking
                    saved["requests"],
                    Usage(**saved["usage"]),
                    saved["messages"],
                )
    return answers


def refused(model: ClosedModel, documents: dict[str, Document], questions: list[Question]) -> set[Question]:
    """The questions the model's lab refused to let it answer."""
    answers = cached(model, documents, questions)
    return {question for question, answer in answers.items() if (answer.error or "").startswith(REFUSED)}


def unrefused(
    models: Iterable[ClosedModel], documents: dict[str, Document], questions: list[Question]
) -> list[Question]:
    """The questions none of the models refused. Only these are scored, for every model alike, so that a
    score measures the model and not its lab's filter."""
    dropped = set().union(*(refused(model, documents, questions) for model in models))
    return [question for question in questions if question not in dropped]


def missing(
    model: ClosedModel, documents: dict[str, Document], questions: list[Question], *, again: bool = False
) -> list[Question]:
    """The questions the model has no current answer to: with again, no current ranking for."""
    answers = cached(model, documents, questions)
    return [
        question
        for question in questions
        if question not in answers or (again and answers[question].ranking is None)
    ]


def save(model: ClosedModel, document: Document, answers: dict[Question, Answer]) -> None:
    """The pair's file: the model's answers to the document's questions."""
    record = {
        "doc_id": document.doc_id,
        "text_sha256": document.sha256,
        "model": model.name,
        "api": model.api,
        "asking": ASKING,
        "answers": {
            str(question.cut): {
                "candidates": question.shown,
                **asdict(answers[question]),
                "error": answers[question].error or "",
            }
            for question in sorted(answers, key=lambda question: question.cut)
        },
    }
    atomic.write(path(document.doc_id, model.name), f"{json.dumps(record, ensure_ascii=False)}\n".encode())


def summary(model: ClosedModel, documents: dict[str, Document], questions: list[Question]) -> str:
    """One line on where the model stands: how many questions it has answered, and how many of those
    without a ranking, by reason."""
    answers = cached(model, documents, questions)
    errors = Counter(answer.error.split(":")[0] for answer in answers.values() if answer.error is not None)
    line = f"{model.name}: {len(answers):,} of {len(questions):,} questions answered"
    if errors:
        counts = ", ".join(f"{count:,} {error}" for error, count in errors.most_common())
        line += f"; {errors.total():,} without a ranking ({counts})"
    return line
