"""Score: how well a closed model's ranking of a question's candidates agrees with the expected order.
The real word comes above the decoys, which are hard words too, so only the text tells it from them.
Among the open models' guesses a better model's guess comes before a worse one's, and every guess
comes above the random word. Each part is an AUC: the share of candidate pairs the ranking puts in the
expected order, where 1 is every pair, 0.5 is what a random ranking gets and 0 is every pair reversed."""

from collections.abc import Iterable
from dataclasses import dataclass
from itertools import combinations
from statistics import fmean

from shannon_game.questions import DECOY, GUESS, RANDOM, REAL, Candidate

CHANCE = 0.5  # what a random ranking scores on every part


@dataclass(frozen=True)
class Parts:
    """One ranking's agreement with the expected order, in three parts. A part is None when the question
    has no pair to judge it by."""

    real: float | None  # of the decoys, the share ranked below the real word
    random: float | None  # of the guesses, the share ranked above the random word
    order: float | None  # of the pairs of guesses, the share with the better open model's guess ranked higher
    first: bool  # the real word is ranked first


def parts(candidates: list[Candidate], ranking: list[str] | None) -> Parts:
    """Score a ranking: the candidates' words, most likely first. No ranking scores as chance on every
    part."""
    kinds = [candidate.kind for candidate in candidates]
    words = [candidate.word for candidate in candidates]
    guesses = [index for index, kind in enumerate(kinds) if kind == GUESS]
    decoys = [index for index, kind in enumerate(kinds) if kind == DECOY]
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
        return Parts(
            CHANCE if decoys else None,
            CHANCE if has_random else None,
            CHANCE if pairs else None,
            first=False,
        )
    if sorted(ranking) != sorted(words):
        msg = f"{ranking} doesn't rank each of {words} once"
        raise ValueError(msg)
    place = [ranking.index(word) for word in words]  # each candidate's place in the ranking
    real = place[kinds.index(REAL)]
    return Parts(
        real=share(real < place[decoy] for decoy in decoys) if decoys else None,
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
    real = [part.real for part in scored if part.real is not None]
    random = [part.random for part in scored if part.random is not None]
    order = [part.order for part in scored if part.order is not None]
    if not real or not random or not order:
        msg = "No question has a decoy, a random word and two open models' guesses: nothing to average"
        raise ValueError(msg)
    first = fmean(part.first for part in scored)
    return Score(
        fmean([fmean(real), fmean(random), fmean(order)]),
        fmean(real),
        fmean(random),
        fmean(order),
        first,
        unranked,
    )
