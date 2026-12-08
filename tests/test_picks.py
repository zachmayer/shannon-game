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


def test_words_are_as_hard_as_their_median_loss_across_models() -> None:
    assert picks.hardness(LOSS).tolist() == [8.0, 0.2, 5.0, 3.0, 5.0]
    assert picks.hardest(LOSS, count=3).tolist() == [0, 2, 4]  # the tie goes to the earlier word


def test_picks_are_the_hardest_words_that_may_be_asked(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(picks, "COUNT", 2)
    # two models on six words: medians of 35, 1, 4, 5.5, 5.5 and 5.5 nats
    loss = np.array(
        [
            [20.0, 1.0, 2.0, 1.0, 1.0, 5.0],
            [50.0, 1.0, 6.0, 10.0, 10.0, 6.0],
        ]
    )
    assert picks.picked(loss, np.ones(6, dtype=bool)).tolist() == [0, 3]  # hardest first; a tie: the earlier
    # a word that may not be asked is never picked, however hard it is
    assert picks.picked(loss, np.array([0, 1, 1, 0, 1, 1], dtype=bool)).tolist() == [4, 5]


def test_a_document_with_fewer_words_than_the_count_has_them_all_picked() -> None:
    assert picks.picked(LOSS, np.array([1, 0, 1, 1, 0], dtype=bool)).tolist() == [0, 2, 3]


def save_losses(document: inputs.Document, loss: list[list[float]]) -> None:
    spans = words.split(document.text)
    panel.save(document, MODELS[: len(loss)], panel.WordLosses(spans, [], np.array(loss)))


def test_the_file_lists_each_documents_picks_in_the_texts_order_and_reads_back(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(picks, "COUNT", 2)
    document = inputs.Document("doc", "# T\nhi there you")  # T, hi, there, you
    bit = picks.LN2
    # two models: medians of 2, 2, 35 and 5 bits, so "there" is the hardest word and "you" the next
    save_losses(document, [[1 * bit, 2 * bit, 30 * bit, 1 * bit], [3 * bit, 2 * bit, 40 * bit, 9 * bit]])
    picks.write([document], MODELS[:2])
    assert picks.PICKED.read_text().splitlines() == [
        "doc_id,rank,start,first,end,bits,before,word",
        "doc,1,6,7,12,35.000,# T hi,there",
        "doc,2,12,13,16,5.000,# T hi there,you",
    ]
    assert picks.read()[1] == picks.Pick("doc", 2, Word(12, 13, 16), 5.0)


def test_a_word_inside_a_link_is_never_picked(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    document = inputs.Document("doc", "# T\n[hi](https://x.com/1859302934) there")
    # T, hi, https, x, com, 1859302934, there: the link holds the hardest words
    save_losses(document, [[1.0, 2.0, 1.0, 1.0, 1.0, 3.0, 3.0], [2.0, 20.0, 9.0, 9.0, 9.0, 30.0, 5.0]])
    picks.write([document], MODELS[:2])
    assert [line.rsplit(",", 1)[1] for line in picks.PICKED.read_text().splitlines()[1:]] == ["T", "there"]


def test_a_handle_is_never_picked(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    document = inputs.Document("doc", "# T\n@sama said hi")  # T, sama, said, hi
    save_losses(document, [[1.0, 1.0, 1.0, 1.0], [2.0, 30.0, 9.0, 3.0]])
    picks.write([document], MODELS[:2])
    assert [line.rsplit(",", 1)[1] for line in picks.PICKED.read_text().splitlines()[1:]] == [
        "T",
        "said",
        "hi",
    ]


def test_a_document_without_word_losses_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    with pytest.raises(ValueError, match="run make words"):
        picks.write([inputs.Document("doc", "# T\nhi there")], MODELS[:2])
