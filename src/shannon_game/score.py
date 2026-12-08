"""Score: where a closed model ranks the real word among a question's candidates. An answer comes down
to one number, the real word's place (1 is first) among the question's candidates, and every measure
is a function of the two."""

import math
from collections.abc import Callable
from statistics import fmean

from shannon_game.questions import REAL, Candidate

# Each measure of one answer, from the real word's place and the number of candidates.
MEASURES: dict[str, Callable[[int, int], float]] = {
    "first": lambda place, _count: float(place == 1),  # the real word is ranked first
    "mrr": lambda place, _count: 1 / place,  # the reciprocal of its rank: averaged, the mean reciprocal rank
    # the share of the other candidates ranked below it
    "pairwise": lambda place, count: (count - place) / (count - 1),
    "log2_place": lambda place, _count: math.log2(place),  # the bits it takes to say where it is
}
LOWER_IS_BETTER = frozenset({"log2_place"})  # every other measure is better when higher
# The score the README ranks models by and charts: one of MEASURES (Zach chose the mean reciprocal rank,
# 2026-12-08). The others are in models.csv.
HEADLINE = "mrr"


def place(candidates: list[Candidate], ranking: list[str] | None) -> int | None:
    """The real word's place in a ranking, the candidates' words most likely first: 1 is first. None for
    no ranking."""
    words = [candidate.word for candidate in candidates]
    if len(words) < 2:  # noqa: PLR2004 -- a ranking needs two candidates
        msg = f"A question needs at least two candidates, not {len(words)}"
        raise ValueError(msg)
    if ranking is None:
        return None
    if sorted(ranking) != sorted(words):
        msg = f"{ranking} doesn't rank each of {words} once"
        raise ValueError(msg)
    (real,) = [candidate.word for candidate in candidates if candidate.kind == REAL]
    return ranking.index(real) + 1


def chance(measure: str, count: int) -> float:
    """What a random ranking of count candidates gets on a measure: every place is as likely."""
    return fmean(MEASURES[measure](place, count) for place in range(1, count + 1))


def value(measure: str, place: int | None, count: int) -> float:
    """One answer's value on a measure. An answer with no ranking gets what a random ranking would, and
    is never first."""
    if place is None:
        return 0.0 if measure == "first" else chance(measure, count)
    return MEASURES[measure](place, count)
