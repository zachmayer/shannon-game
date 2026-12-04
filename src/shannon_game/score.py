"""Score: how well a closed model's ranking of a question's candidates agrees with the expected order.
The real word comes first, then the open models' guesses, a better model's guess before a worse one's,
and the random word last. Each part is an AUC: the share of candidate pairs the ranking puts in the
expected order, where 1 is every pair, 0.5 is what a random ranking gets and 0 is every pair reversed."""

from collections.abc import Iterable
from dataclasses import dataclass
from itertools import combinations
from statistics import fmean

from shannon_game.questions import GUESS, RANDOM, REAL, Candidate

CHANCE = 0.5  # what a random ranking scores on every part


@dataclass(frozen=True)
class Parts:
    """One ranking's agreement with the expected order, in three parts. A part is None when the question
    has no pair to judge it by."""

    real: float  # of the other candidates, the share ranked below the real word
    random: float | None  # of the guesses, the share ranked above the random word
    order: float | None  # of the pairs of guesses, the share with the better open model's guess ranked higher
    first: bool  # the real word is ranked first


def parts(candidates: list[Candidate], ranking: list[int] | None) -> Parts:
    """Score a ranking: the candidates' numbers (1 is the first candidate), most likely first. No ranking
    scores as chance on every part."""
    kinds = [candidate.kind for candidate in candidates]
    guesses = [index for index, kind in enumerate(kinds) if kind == GUESS]
    pairs = [
        (high, low) if candidates[high].best_score > candidates[low].best_score else (low, high)
        for high, low in combinations(guesses, 2)
        if candidates[high].best_score != candidates[low].best_score
    ]
    has_random = RANDOM in kinds and bool(guesses)
    if len(candidates) < 2:  # noqa: PLR2004 -- a ranking needs two candidates
        msg = f"A question needs at least two candidates, not {len(candidates)}"
        raise ValueError(msg)
    if ranking is None:
        return Parts(CHANCE, CHANCE if has_random else None, CHANCE if pairs else None, first=False)
    if sorted(ranking) != list(range(1, len(candidates) + 1)):
        msg = f"{ranking} doesn't rank each of {len(candidates)} candidates once"
        raise ValueError(msg)
    place = {number - 1: position for position, number in enumerate(ranking)}  # candidate index -> its place
    real = place[kinds.index(REAL)]
    return Parts(
        real=(len(candidates) - 1 - real) / (len(candidates) - 1),
        random=share(place[guess] < place[kinds.index(RANDOM)] for guess in guesses) if has_random else None,
        order=share(place[better] < place[worse] for better, worse in pairs) if pairs else None,
        first=real == 0,
    )


def share(hits: Iterable[bool]) -> float:
    return fmean(hits)


@dataclass(frozen=True)
class Score:
    """A model's score over its questions: the mean of the three parts, each a mean over the questions
    that have it."""

    score: float
    real: float
    random: float
    order: float
    first: float  # the share of questions with the real word ranked first
    unranked: int  # questions the model gave no ranking for, scored as chance


def score(scored: list[Parts], unranked: int) -> Score:
    random = [part.random for part in scored if part.random is not None]
    order = [part.order for part in scored if part.order is not None]
    if not random or not order:
        msg = "No question has a random word and two guesses from different open models: nothing to average"
        raise ValueError(msg)
    real = fmean(part.real for part in scored)
    first = fmean(part.first for part in scored)
    return Score(
        fmean([real, fmean(random), fmean(order)]), real, fmean(random), fmean(order), first, unranked
    )
