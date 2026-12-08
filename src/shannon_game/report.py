"""Report: each closed model's score over the questions, from its cached answers.
outputs/results/models.csv, in git, holds one row per model that has answered every question."""

import csv
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
from everything_is_tokens import inputs

from shannon_game import answers, score
from shannon_game.closed import ClosedModel
from shannon_game.questions import Question

MODELS = Path("outputs/results/models.csv")
RESAMPLES = 10_000


@dataclass(frozen=True)
class Result:
    model: str
    score: score.Score
    usd: float  # what its answers cost at list prices, from the tokens its API reported
    by_document: dict[str, list[score.Parts]]  # each question's parts, by document: what rank ranges resample

    @property
    def questions(self) -> int:
        return sum(len(scored) for scored in self.by_document.values())


def result(model: ClosedModel, documents: dict[str, inputs.Document], asked: list[Question]) -> Result | None:
    """The model's score, or None if it hasn't answered every question: models are compared on the same
    questions."""
    found: dict[str, dict[int, answers.Answer]] = {}
    by_document: dict[str, list[score.Parts]] = {}
    unranked, usd = 0, 0.0
    for question in asked:
        if question.doc_id not in found:
            found[question.doc_id] = answers.cached(documents[question.doc_id], model)
        answer = answers.answered(found[question.doc_id], question)
        if answer is None:
            return None
        by_document.setdefault(question.doc_id, []).append(score.parts(question.candidates, answer.ranking))
        unranked += answer.ranking is None
        usd += model.usd(answer.usage)
    scored = [parts for listed in by_document.values() for parts in listed]
    return Result(model.name, score.score(scored, unranked), usd, by_document)


def rank_ranges(
    results: list[Result], domains: dict[str, str], resamples: int = RESAMPLES
) -> list[tuple[int, int]]:
    """Each model's rank as the middle 95% of its ranks over bootstrap resamples: documents drawn with
    replacement within each domain, every model scored on the same draws. (low, high), the same when every
    resample agrees. It treats documents as independent, though several come from one source."""
    doc_ids = sorted(results[0].by_document)
    # [model, document, 6]: each part's sum over the document's questions, then how many questions have it
    totals = np.array([[sums(found.by_document[doc_id]) for doc_id in doc_ids] for found in results])
    domain = np.array([domains[doc_id] for doc_id in doc_ids])
    rng = np.random.default_rng(0)
    drawn = np.zeros((len(results), resamples, totals.shape[2]))
    for name in sorted(set(domain)):  # every resample keeps each domain's document count
        rows = np.flatnonzero(domain == name)
        draws = rows[rng.integers(len(rows), size=(resamples, len(rows)))]
        for index in range(len(results)):
            drawn[index] += totals[index][draws].sum(axis=1)
    scores = (drawn[:, :, 0::2] / drawn[:, :, 1::2]).mean(axis=2)  # [model, resample]: the mean of the parts
    ranks = (-scores).argsort(axis=0).argsort(axis=0) + 1
    low, high = np.quantile(ranks, [0.025, 0.975], axis=1, method="inverted_cdf")
    return list(zip(low.astype(int).tolist(), high.astype(int).tolist(), strict=True))


def sums(scored: list[score.Parts]) -> list[float]:
    """A document's questions as six numbers: each part's sum, then the number of questions that have it."""
    real = [parts.real for parts in scored if parts.real is not None]
    random = [parts.random for parts in scored if parts.random is not None]
    order = [parts.order for parts in scored if parts.order is not None]
    return [
        sum(real),
        len(real),
        sum(random),
        len(random),
        sum(order),
        len(order),
    ]


def write(results: list[Result], ranges: list[tuple[int, int]]) -> None:
    """outputs/results/models.csv, best score first."""
    MODELS.parent.mkdir(parents=True, exist_ok=True)
    with MODELS.open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(
            ["model", *asdict(results[0].score), "rank_low", "rank_high", "questions", "usd", "usd_per_1000"]
        )
        for found, (low, high) in ranked(results, ranges):
            values = asdict(found.score).values()
            writer.writerow(
                [
                    found.model,
                    *(f"{value:.4f}" if isinstance(value, float) else value for value in values),
                    low,
                    high,
                    found.questions,
                    f"{found.usd:.2f}",
                    f"{1000 * found.usd / found.questions:.2f}",
                ]
            )


def ranked(results: list[Result], ranges: list[tuple[int, int]]) -> list[tuple[Result, tuple[int, int]]]:
    """The results with their rank ranges, best score first."""
    return sorted(zip(results, ranges, strict=True), key=lambda pair: -pair[0].score.score)


def table(results: list[Result], ranges: list[tuple[int, int]]) -> str:
    """The same results as text, for the terminal."""
    head = ("rank", "model", "score", "real", "random", "order", "first", "unranked", "$/1,000")
    lines = [f"{head[0]:<7}{head[1]:<26}" + "".join(f"{name:>9}" for name in head[2:])]
    for found, (low, high) in ranked(results, ranges):
        rank = str(low) if low == high else f"{low}\N{EN DASH}{high}"
        one = found.score
        lines.append(
            f"{rank:<7}{found.model:<26}{one.score:>9.3f}{one.real:>9.3f}{one.random:>9.3f}{one.order:>9.3f}"
            f"{one.first:>9.1%}{one.unranked:>9}{1000 * found.usd / found.questions:>9.2f}"
        )
    return "\n".join(lines)
