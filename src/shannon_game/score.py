"""Score: how near a closed model's ranking of a question's candidates is to the official order. It is
Spearman's rank correlation, with each candidate weighted by 1/its official rank so that the top counts most.
The official order scores 1, its reverse -1, and a random order 0 on average."""

from collections.abc import Sequence

import numpy as np

from shannon_game.questions import Question

NO_RANKING = 0.0  # the score of an answer that isn't a ranking: a random one's, on average
LEVEL = 0.8  # the confidence of a score's interval
DRAWS = 10_000  # sets of documents an interval is drawn from


def ranks(question: Question, ranking: list[str] | None) -> tuple[int, ...] | None:
    """Where a ranking puts each of the question's candidates, in the official order: 1 is first. None for no
    ranking."""
    if ranking is None:
        return None
    if sorted(ranking) != sorted(question.official):
        msg = f"{ranking} doesn't rank each of {question.official} once"
        raise ValueError(msg)
    return tuple(ranking.index(candidate) + 1 for candidate in question.official)


def score(given: Sequence[int] | None) -> float:
    """An answer's score, from the rank it gave each candidate, in the official order."""
    if given is None:
        return NO_RANKING
    official = np.arange(1, len(given) + 1)
    weight = 1 / official
    x = official - np.average(official, weights=weight)
    y = np.array(given) - np.average(given, weights=weight)
    return float(np.sum(weight * x * y) / np.sqrt(np.sum(weight * x**2) * np.sum(weight * y**2)))


def intervals(scores: np.ndarray, questions: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:
    """The low and high ends of each model's interval, from its mean scores: a row a document, a column a
    model. questions is how many each document has, if they differ: a document counts for as much as it has.
    It is a bootstrap: the middle LEVEL of the model's mean scores on as many documents, drawn from these with
    replacement, DRAWS times. Every model gets the same draws, and every run."""
    count = len(scores)
    drawn = np.random.default_rng(0).integers(count, size=(DRAWS, count))
    weight = np.ones(count) if questions is None else questions
    means = (scores * weight[:, None])[drawn].sum(axis=1) / weight[drawn].sum(axis=1)[:, None]
    low, high = np.quantile(means, [(1 - LEVEL) / 2, (1 + LEVEL) / 2], axis=0)
    return low, high
