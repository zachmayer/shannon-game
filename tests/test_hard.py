from pathlib import Path

import numpy as np
import pytest
from everything_is_tokens import inputs

from shannon_game import hard, panel, words
from shannon_game.words import Word

# three models (rows) on five words (columns), in nats
LOSS = np.array(
    [
        [9.0, 0.1, 5.0, 3.0, 5.0],
        [8.0, 0.2, 4.0, 0.5, 4.0],
        [7.0, 0.3, 6.0, 4.0, 6.0],
    ]
)


def test_words_rank_by_their_median_loss_across_models() -> None:
    # medians 8, 0.2, 5, 3 and 5: the tie goes to the earlier word
    assert hard.hardest(LOSS, count=3).tolist() == [0, 2, 4]


def test_the_file_lists_each_documents_hard_words_and_reads_back(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    document = inputs.Document("doc", "# T\nhi there")
    spans = [Word(1, 2, 3), Word(3, 4, 6), Word(6, 7, 12)]  # " T", "\nhi", " there"
    panel.save(document, [], panel.WordLosses(spans, [], np.array([[1.0, 5.0, 3.0], [2.0, 7.0, 3.0]])))
    hard.write([document], [])
    assert hard.HARD_WORDS.read_text().splitlines() == [
        "doc_id,rank,start,first,end,median_loss,before,word",
        "doc,1,3,4,6,6.000,# T,hi",
        "doc,2,6,7,12,3.000,# T hi,there",
        "doc,3,1,2,3,1.500,#,T",
    ]
    assert hard.read()[0] == hard.HardWord("doc", 1, Word(3, 4, 6), 6.0)


def test_a_word_inside_a_link_is_never_a_hard_word(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    document = inputs.Document("doc", "# T\n[hi](https://x.com/1859302934) there")
    spans = words.split(document.text)  # T, hi, https, x, com, 1859302934, there
    loss = np.array([[1.0, 20.0, 9.0, 9.0, 9.0, 30.0, 3.0]])  # the link is the hardest part to predict
    panel.save(document, [], panel.WordLosses(spans, [], loss))
    hard.write([document], [])
    assert [line.rsplit(",", 1)[1] for line in hard.HARD_WORDS.read_text().splitlines()[1:]] == ["there", "T"]


def test_a_handle_is_never_a_hard_word(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    document = inputs.Document("doc", "# T\n@sama said hi")
    spans = words.split(document.text)  # T, sama, said, hi
    loss = np.array([[1.0, 30.0, 9.0, 3.0]])  # the handle is the hardest word to predict
    panel.save(document, [], panel.WordLosses(spans, [], loss))
    hard.write([document], [])
    assert [line.rsplit(",", 1)[1] for line in hard.HARD_WORDS.read_text().splitlines()[1:]] == [
        "said",
        "hi",
        "T",
    ]


def test_a_document_without_word_losses_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    with pytest.raises(ValueError, match="run make words"):
        hard.write([inputs.Document("doc", "# T\nhi there")], [])
