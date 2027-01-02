import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from shannon_game import score
from shannon_game.questions import Question

OFFICIAL = tuple(range(1, 11))
QUESTION = Question("doc", 900, ("the real one", "the likeliest", "the next", "from elsewhere"))


def moved(rank: int, to: int) -> tuple[int, ...]:
    """The ranks of a model that gives the official order but for one candidate, ranked elsewhere."""
    order = [candidate for candidate in OFFICIAL if candidate != rank]
    order.insert(to - 1, rank)
    return tuple(order.index(candidate) + 1 for candidate in OFFICIAL)


def test_an_answer_comes_down_to_the_rank_it_gives_each_candidate_in_the_official_order() -> None:
    ranking = ["the likeliest", "the next", "the real one", "from elsewhere"]
    assert score.ranks(QUESTION, ranking) == (3, 1, 2, 4)
    assert score.ranks(QUESTION, None) is None


@pytest.mark.parametrize(
    "ranking",
    [
        ["the real one", "the likeliest", "the next"],  # one left out
        ["the real one", "the real one", "the likeliest", "the next"],  # one twice, in place of another
        ["the real one", "the likeliest", "the next", "From elsewhere"],  # one in another case
    ],
)
def test_a_ranking_must_hold_each_candidate_once(ranking: list[str]) -> None:
    with pytest.raises(ValueError, match="doesn't rank each"):
        score.ranks(QUESTION, ranking)


@pytest.mark.parametrize(
    ("ranks", "expected"),
    [
        (OFFICIAL, 1.0),
        (OFFICIAL[::-1], -1.0),
        (moved(1, 2), 0.966),  # the real phrase second, and all the rest in order
        (moved(1, 3), 0.889),
        (moved(1, 10), -0.116),  # the real phrase last
        (moved(10, 9), 0.995),  # the last two swapped: the bottom of the order counts less than the top
        (moved(10, 1), 0.750),  # the phrase from elsewhere first
        (None, 0.0),  # no ranking
    ],
)
def test_the_score_of_known_orders(ranks: tuple[int, ...] | None, expected: float) -> None:
    assert score.score(ranks) == pytest.approx(expected, abs=0.0005)


@given(st.permutations(OFFICIAL))
def test_the_score_is_the_correlation_weighted_by_the_official_ranks_reciprocal(ranks: list[int]) -> None:
    covariance = np.cov(OFFICIAL, ranks, aweights=1 / np.array(OFFICIAL))
    expected = covariance[0, 1] / np.sqrt(covariance[0, 0] * covariance[1, 1])
    assert score.score(ranks) == pytest.approx(expected)


@given(st.permutations(OFFICIAL))
def test_an_order_and_its_reverse_cancel_out_so_a_random_one_scores_0_on_average(ranks: list[int]) -> None:
    assert score.score([11 - rank for rank in ranks]) == pytest.approx(-score.score(ranks))


def test_an_interval_is_the_middle_of_a_models_mean_scores_on_documents_drawn_again() -> None:
    scores = np.random.default_rng(1).normal(0.4, 0.1, size=(400, 1))
    reach = 1.2816 * scores.std() / 20  # the middle 80% of a normal distribution: the mean of 400 draws
    (low,), (high,) = score.intervals(scores, np.ones(400))
    assert (low, high) == pytest.approx((scores.mean() - reach, scores.mean() + reach), abs=0.0005)


def test_a_document_counts_for_as_many_questions_as_it_has() -> None:
    scores = np.random.default_rng(1).normal(0.4, 0.1, size=(22, 1))
    same = score.intervals(scores, np.full(22, 7))
    assert np.allclose(same, score.intervals(scores, np.ones(22)))
    mostly = np.where(np.arange(22) == 0, 1e9, 1)  # nearly every draw with the first document is its score
    low, high = score.intervals(scores, mostly)
    assert scores[0, 0] == pytest.approx(low[0], abs=0.001) or scores[0, 0] == pytest.approx(
        high[0], abs=0.001
    )


def test_every_model_gets_the_same_draws_every_time() -> None:
    scores = np.random.default_rng(1).normal(0.4, 0.1, size=(22, 1))
    low, high = score.intervals(np.hstack([scores, scores + 0.1]), np.ones(22))
    assert (low[1] - low[0], high[1] - high[0]) == pytest.approx((0.1, 0.1))
    again = score.intervals(scores, np.ones(22))
    assert (low[0], high[0]) == pytest.approx((again[0][0], again[1][0]))
