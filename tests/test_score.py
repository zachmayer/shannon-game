import pytest

from shannon_game import score
from shannon_game.questions import GUESS, RANDOM, REAL, Candidate

# shown in this order
CANDIDATES = [
    Candidate("lung", GUESS, 3, "good", 0.8),
    Candidate("scissure", REAL, 0, "", 0.0),
    Candidate("xylophone", RANDOM, 0, "", 0.0),
    Candidate("side", GUESS, 1, "fair", 0.5),
    Candidate("the", GUESS, 2, "poor", 0.2),
]
EXPECTED = ["scissure", "lung", "side", "the", "xylophone"]


def test_the_expected_order_scores_one_on_every_part() -> None:
    assert score.parts(CANDIDATES, EXPECTED) == score.Parts(real=1.0, random=1.0, order=1.0, first=True)


def test_the_reverse_order_scores_zero() -> None:
    assert score.parts(CANDIDATES, ["xylophone", "the", "side", "lung", "scissure"]) == score.Parts(
        real=0.0, random=0.0, order=0.0, first=False
    )


def test_each_part_is_the_share_of_its_pairs_in_the_expected_order() -> None:
    # the real word second of five: above 3 of the 4 others. The random word above 1 of the 3 guesses.
    # Of the guess pairs, lung > side and lung > the hold, side > the doesn't.
    found = score.parts(CANDIDATES, ["lung", "scissure", "the", "xylophone", "side"])
    assert (found.real, found.first) == (0.75, False)
    assert (found.random, found.order) == (pytest.approx(2 / 3), pytest.approx(2 / 3))


def test_no_ranking_scores_as_chance() -> None:
    assert score.parts(CANDIDATES, None) == score.Parts(real=0.5, random=0.5, order=0.5, first=False)


def test_a_part_with_no_pairs_is_left_out() -> None:
    two = [Candidate("scissure", REAL, 0, "", 0.0), Candidate("xylophone", RANDOM, 0, "", 0.0)]
    assert score.parts(two, ["scissure", "xylophone"]) == score.Parts(
        real=1.0, random=None, order=None, first=True
    )
    tied = [*two, Candidate("lung", GUESS, 1, "good", 0.8), Candidate("side", GUESS, 1, "good", 0.8)]
    ranking = ["scissure", "lung", "side", "xylophone"]
    assert score.parts(tied, ranking).order is None  # two guesses whose best model is the same one


@pytest.mark.parametrize(
    "ranking",
    [
        ["scissure", "lung", "side", "the"],  # one left out
        ["scissure", "scissure", "lung", "side", "the"],  # one twice, in place of another
        ["scissure", "lung", "side", "the", "Xylophone"],  # one in another case
    ],
)
def test_a_ranking_must_hold_each_candidate_once(ranking: list[str]) -> None:
    with pytest.raises(ValueError, match="doesn't rank each"):
        score.parts(CANDIDATES, ranking)


def test_a_models_score_is_the_mean_of_its_three_parts() -> None:
    scored = [score.parts(CANDIDATES, EXPECTED), score.parts(CANDIDATES, None)]
    found = score.score(scored, unranked=1)
    assert found == score.Score(score=0.75, real=0.75, random=0.75, order=0.75, first=0.5, unranked=1)


def test_a_score_needs_every_part() -> None:
    two = [Candidate("scissure", REAL, 0, "", 0.0), Candidate("xylophone", RANDOM, 0, "", 0.0)]
    with pytest.raises(ValueError, match="nothing to average"):
        score.score([score.parts(two, ["scissure", "xylophone"])], unranked=0)
