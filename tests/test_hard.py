import numpy as np

from shannon_game.hard import BET, hardest

# three models (rows) on five words (columns), in nats
LOSS = np.array(
    [
        [9.0, 0.1, 5.0, 3.0, 5.0],
        [8.0, 0.2, 4.0, 0.5, 4.0],
        [7.0, 0.3, 6.0, 4.0, 6.0],
    ]
)


def test_words_rank_by_their_median_loss_across_models() -> None:
    assert hardest(LOSS, count=3, bettors=0).tolist() == [
        0,
        2,
        4,
    ]  # medians 8, 5 and 5: the tie goes to the earlier


def test_only_words_some_model_bet_on_are_in_the_running() -> None:
    # nobody gave words 0, 2 or 4 an even chance; one model did for word 3, all three for word 1
    assert hardest(LOSS, count=3, bettors=1).tolist() == [3, 1]
    assert hardest(LOSS, count=3, bettors=3).tolist() == [1]


def test_a_bet_is_more_than_an_even_chance() -> None:
    assert hardest(np.array([[BET - 0.01, BET + 0.01]]), count=2, bettors=1).tolist() == [0]
