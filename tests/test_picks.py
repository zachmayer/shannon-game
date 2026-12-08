from pathlib import Path

import numpy as np
import pytest
from everything_is_tokens import inputs

from shannon_game import panel, picks, words
from shannon_game.words import Word

# three models (rows) on five words (columns), in nats
LOSS = np.array(
    [
        [9.0, 0.1, 5.0, 3.0, 5.0],
        [8.0, 0.2, 4.0, 0.5, 4.0],
        [7.0, 0.3, 6.0, 4.0, 6.0],
    ]
)
MODELS = [
    inputs.Model(name, f"org/{name}", "abc", "L4", "<s>", False, True, False, 1.0, "bfloat16", False)  # noqa: FBT003 -- its fields
    for name in ("good", "fair", "poor", "worst")
]
SCORES = {"good": 0.8, "fair": 0.7, "poor": 0.6, "worst": 0.5}


def test_words_are_as_hard_as_their_median_loss_across_models() -> None:
    # medians 8, 0.2, 5, 3 and 5: the tie goes to the earlier word
    assert picks.hardest(LOSS, count=3).tolist() == [0, 2, 4]


def test_models_are_ordered_by_score_whatever_their_rows_order() -> None:
    assert picks.best_first(["poor", "good", "fair"], SCORES).tolist() == [1, 2, 0]


def test_a_gap_is_the_worse_halfs_mean_loss_less_the_better_halfs() -> None:
    better, worse = picks.halves(LOSS, np.array([1, 0, 2]))  # the middle model of three is in the worse half
    assert better.tolist() == [8.0, 0.2, 4.0, 0.5, 4.0]
    assert worse.tolist() == [8.0, 0.2, 5.5, 3.5, 5.5]


def test_picks_are_the_widest_gaps_once_the_hardest_words_are_set_aside(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(picks, "SET_ASIDE", 1)
    monkeypatch.setattr(picks, "COUNT", 2)
    # the better model (row 0), then the worse: gaps of 30, 0, 4, 9, 9 and 1 nats
    loss = np.array(
        [
            [20.0, 1.0, 2.0, 1.0, 1.0, 5.0],
            [50.0, 1.0, 6.0, 10.0, 10.0, 6.0],
        ]
    )
    everything = np.ones(6, dtype=bool)
    # the first word has the widest gap, but it is the hardest (median 35), so it is set aside
    assert picks.picked(loss, everything, np.array([0, 1])).tolist() == [3, 4]  # a tie: the earlier first
    # a word that may not be asked is neither set aside nor picked: the hardest of the rest is set aside
    assert picks.picked(loss, np.array([0, 1, 1, 0, 1, 1], dtype=bool), np.array([0, 1])).tolist() == [2, 5]
    # with the models the other way round, every gap changes sign
    assert picks.picked(loss, everything, np.array([1, 0])).tolist() == [1, 5]


def save_losses(document: inputs.Document, loss: list[list[float]]) -> None:
    spans = words.split(document.text)
    panel.save(document, MODELS[: len(loss)], panel.WordLosses(spans, [], np.array(loss)))


def test_the_file_lists_each_documents_picks_in_the_texts_order_and_reads_back(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(picks, "SET_ASIDE", 1)
    monkeypatch.setattr(picks, "COUNT", 2)
    document = inputs.Document("doc", "# T\nhi there you")  # T, hi, there, you
    bit = picks.LN2
    # the good model, then the poor one: "there" is the hardest word, and "you" has the widest gap left
    save_losses(document, [[1 * bit, 2 * bit, 30 * bit, 1 * bit], [3 * bit, 2 * bit, 40 * bit, 9 * bit]])
    picks.write([document], MODELS[:2], SCORES)
    assert picks.PICKED.read_text().splitlines() == [
        "doc_id,rank,start,first,end,better_bits,worse_bits,before,word",
        "doc,2,1,2,3,1.000,3.000,#,T",
        "doc,1,12,13,16,1.000,9.000,# T hi there,you",
    ]
    assert picks.read()[1] == picks.Pick("doc", 1, Word(12, 13, 16), 1.0, 9.0)


def test_a_word_inside_a_link_is_never_picked(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(picks, "SET_ASIDE", 0)
    document = inputs.Document("doc", "# T\n[hi](https://x.com/1859302934) there")
    # T, hi, https, x, com, 1859302934, there: the link has the widest gaps
    save_losses(document, [[1.0, 2.0, 1.0, 1.0, 1.0, 3.0, 3.0], [2.0, 20.0, 9.0, 9.0, 9.0, 30.0, 5.0]])
    picks.write([document], MODELS[:2], SCORES)
    assert [line.rsplit(",", 1)[1] for line in picks.PICKED.read_text().splitlines()[1:]] == ["T", "there"]


def test_a_handle_is_never_picked(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(picks, "SET_ASIDE", 0)
    document = inputs.Document("doc", "# T\n@sama said hi")  # T, sama, said, hi
    save_losses(document, [[1.0, 1.0, 1.0, 1.0], [2.0, 30.0, 9.0, 3.0]])
    picks.write([document], MODELS[:2], SCORES)
    assert [line.rsplit(",", 1)[1] for line in picks.PICKED.read_text().splitlines()[1:]] == [
        "T",
        "said",
        "hi",
    ]


def test_a_document_without_word_losses_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    with pytest.raises(ValueError, match="run make words"):
        picks.write([inputs.Document("doc", "# T\nhi there")], MODELS[:2], SCORES)
