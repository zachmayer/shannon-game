"""Report: each closed model's score over the questions, from its cached answers.
outputs/results/models.csv, in git, holds one row per model that has answered every question."""

import csv
from dataclasses import asdict, dataclass
from pathlib import Path

from everything_is_tokens import inputs

from shannon_game import answers, score
from shannon_game.closed import ClosedModel
from shannon_game.questions import Question

MODELS = Path("outputs/results/models.csv")


@dataclass(frozen=True)
class Result:
    model: str
    score: score.Score
    questions: int
    usd: float  # what its answers cost at list prices, from the tokens its API reported


def result(model: ClosedModel, documents: dict[str, inputs.Document], asked: list[Question]) -> Result | None:
    """The model's score, or None if it hasn't answered every question: models are compared on the same
    questions."""
    found: dict[str, dict[int, answers.Answer]] = {}
    scored, unranked, usd = [], 0, 0.0
    for question in asked:
        if question.doc_id not in found:
            found[question.doc_id] = answers.cached(documents[question.doc_id], model)
        answer = answers.answered(found[question.doc_id], question)
        if answer is None:
            return None
        scored.append(score.parts(question.candidates, answer.ranking))
        unranked += answer.ranking is None
        usd += model.usd(answer.usage)
    return Result(model.name, score.score(scored, unranked), len(asked), usd)


def write(results: list[Result]) -> None:
    """outputs/results/models.csv, best score first."""
    MODELS.parent.mkdir(parents=True, exist_ok=True)
    with MODELS.open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["model", *asdict(results[0].score), "questions", "usd", "usd_per_1000"])
        for found in sorted(results, key=lambda found: -found.score.score):
            writer.writerow(
                [
                    found.model,
                    *(
                        f"{value:.4f}" if isinstance(value, float) else value
                        for value in asdict(found.score).values()
                    ),
                    found.questions,
                    f"{found.usd:.2f}",
                    f"{1000 * found.usd / found.questions:.2f}",
                ]
            )


def table(results: list[Result]) -> str:
    """The same results as text, for the terminal."""
    lines = [
        f"{'model':<26}{'score':>7}{'real':>7}{'random':>8}{'order':>7}{'first':>7}{'unranked':>10}{'$/1,000':>9}"
    ]
    lines += [
        f"{found.model:<26}{found.score.score:>7.3f}{found.score.real:>7.3f}{found.score.random:>8.3f}"
        f"{found.score.order:>7.3f}{found.score.first:>7.1%}{found.score.unranked:>10}"
        f"{1000 * found.usd / found.questions:>9.2f}"
        for found in sorted(results, key=lambda found: -found.score.score)
    ]
    return "\n".join(lines)
