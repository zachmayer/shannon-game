import math

import pytest

from shannon_game import score
from shannon_game.questions import REAL, SAMPLED, Candidate

# shown in this order
CANDIDATES = [
    Candidate("lung", SAMPLED),
    Candidate("scissure,", REAL),
    Candidate("side", SAMPLED),
    Candidate("the", SAMPLED),
    Candidate("hilum", SAMPLED),
]


def test_an_answer_comes_down_to_the_real_words_place() -> None:
    assert score.place(CANDIDATES, ["scissure,", "lung", "side", "the", "hilum"]) == 1
    assert score.place(CANDIDATES, ["lung", "side", "scissure,", "the", "hilum"]) == 3  # noqa: PLR2004 -- third
    assert score.place(CANDIDATES, None) is None


@pytest.mark.parametrize(
    "ranking",
    [
        ["scissure,", "lung", "side", "the"],  # one left out
        ["scissure,", "scissure,", "lung", "side", "the"],  # one twice, in place of another
        ["scissure,", "lung", "side", "the", "Hilum"],  # one in another case
    ],
)
def test_a_ranking_must_hold_each_candidate_once(ranking: list[str]) -> None:
    with pytest.raises(ValueError, match="doesn't rank each"):
        score.place(CANDIDATES, ranking)


def test_a_question_needs_two_candidates() -> None:
    with pytest.raises(ValueError, match="at least two candidates"):
        score.place(CANDIDATES[1:2], ["scissure,"])


@pytest.mark.parametrize(
    ("place", "first", "mrr", "pairwise", "log2_place"),
    [
        (1, 1.0, 1.0, 1.0, 0.0),  # first of five: above all four others
        (2, 0.0, 0.5, 0.75, 1.0),
        (5, 0.0, 0.2, 0.0, math.log2(5)),  # last
    ],
)
def test_every_measure_is_made_from_the_place_and_the_number_of_candidates(
    place: int, first: float, mrr: float, pairwise: float, log2_place: float
) -> None:
    found = {name: score.value(name, place, 5) for name in score.MEASURES}
    assert found == pytest.approx(
        {"first": first, "mrr": mrr, "pairwise": pairwise, "log2_place": log2_place}
    )


def test_chance_is_a_random_rankings_mean_over_every_place_a_question_has() -> None:
    assert score.chance("first", 4) == pytest.approx(1 / 4)
    assert score.chance("first", 10) == pytest.approx(1 / 10)  # by the question's own number of candidates
    assert score.chance("mrr", 4) == pytest.approx((1 + 1 / 2 + 1 / 3 + 1 / 4) / 4)
    assert score.chance("pairwise", 4) == score.chance("pairwise", 10) == pytest.approx(0.5)
    assert score.chance("log2_place", 4) == pytest.approx(math.log2(24) / 4)


def test_no_ranking_scores_as_chance_and_is_never_first() -> None:
    found = {name: score.value(name, None, 4) for name in score.MEASURES}
    assert found == pytest.approx(
        {"first": 0.0, "mrr": 25 / 48, "pairwise": 0.5, "log2_place": math.log2(24) / 4}
    )


def test_the_headline_is_one_of_the_measures() -> None:
    assert score.HEADLINE in score.MEASURES
    assert set(score.MEASURES) >= score.LOWER_IS_BETTER
