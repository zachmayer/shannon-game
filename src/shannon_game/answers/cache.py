"""outputs/answers/: one JSON file per (document, model) pair, holding the model's answer to each of the
document's questions. An answer is current until the document's text, the question's candidates, the
model's API name or ASKING changes."""

import json
from collections import Counter
from dataclasses import asdict
from pathlib import Path

from everything_is_tokens import atomic
from everything_is_tokens.inputs import Document

from shannon_game.answers import ASKING, Answer
from shannon_game.closed import ClosedModel, Usage
from shannon_game.questions import Question, by_document

ANSWERS = Path("outputs/answers")


def path(doc_id: str, model_name: str) -> Path:
    return ANSWERS / doc_id / f"{model_name}.json"


def cached(
    model: ClosedModel, documents: dict[str, Document], questions: list[Question]
) -> dict[Question, Answer]:
    """The model's current answers to the questions: each document's in the text's order."""
    answers = {}
    for doc_id, listed in by_document(questions).items():
        file = path(doc_id, model.name)
        if not file.exists():
            continue
        record = json.loads(file.read_text())
        current = (documents[doc_id].sha256, model.api, ASKING)
        if (record["text_sha256"], record["api"], record["asking"]) != current:
            continue
        for question in listed:
            saved = record["answers"].get(str(question.cut))
            if saved is not None and saved["candidates"] == question.words:
                answers[question] = Answer(
                    saved["ranking"],
                    saved["error"] or None,  # a file's error is "" where there is a ranking
                    saved["requests"],
                    Usage(**saved["usage"]),
                )
    return answers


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
                "candidates": question.words,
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
