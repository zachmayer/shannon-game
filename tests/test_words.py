import json
from pathlib import Path

import numpy as np
import pytest
from everything_is_tokens import inputs
from everything_is_tokens.score import SCORING
from hypothesis import given
from hypothesis import strategies as st
from stand_ins import OPEN_MODEL
from tokenizers import Tokenizer, models, pre_tokenizers

from shannon_game import panel, words
from shannon_game.words import Word, byte_offsets, in_link, left_out, loss_between, split, token_ends

DOCUMENT = inputs.Document("doc", "# T\nhi there")


def texts(text: str) -> list[str]:
    """Each word of the text, with the whitespace before it."""
    data = text.encode("utf-8")
    return [data[word.start : word.end].decode("utf-8") for word in split(text)]


def test_a_word_carries_the_whitespace_before_it_and_punctuation_splits_words_and_belongs_to_none() -> None:
    assert texts("The cat's pyjamas cost $3.14, or 1,000 yen.\n\nNew (e.g. here)") == [
        "The", " cat", "s", " pyjamas", " cost", "3", "14", " or", " 1", "000", " yen",
        "\n\nNew", "e", "g", " here",
    ]  # fmt: skip


def test_an_underscore_joins_a_word_and_any_other_punctuation_splits_it() -> None:
    assert texts("fnsym.Func().InlMarks := snake_case + x86_64 __ @full_kelly_") == [
        "fnsym", "Func", "InlMarks", " snake_case", " x86_64", "full_kelly_",
    ]  # fmt: skip


def test_text_written_without_spaces_is_one_word_up_to_its_punctuation() -> None:
    assert texts("東京はカタカナです。Naïve") == ["東京はカタカナです", "Naïve"]


def test_a_superscript_is_a_piece_of_its_own() -> None:
    # the regex package doesn't count it as a letter or digit, as Python's re does: NLTK's words are regex's
    assert texts("10² m") == ["10", "²", " m"]


def test_offsets_are_bytes_not_characters() -> None:
    assert split("naïve café") == [Word(0, 0, 6), Word(6, 7, 12)]
    assert byte_offsets("aé京👍").tolist() == [0, 1, 3, 6, 10]


def outside_links(text: str) -> str:
    """The text's words that aren't inside a link, with a space between them."""
    found = split(text)
    data = text.encode("utf-8")
    return " ".join(
        data[word.first : word.end].decode("utf-8")
        for word, inside in zip(found, in_link(text, found), strict=True)
        if not inside
    )


def test_words_inside_a_links_address_or_its_text_are_marked() -> None:
    text = (
        "Na\u00efve [Zo\u00eb Q](https://x.com/zo\u00eb/status/1859302934) said "
        "<https://example.com/a_(b)> or [wiki](https://en.wikipedia.org/wiki/A_(b)) here "
        "(not a link) and https://bare.example/x."
    )
    # an address written out in the text, with no link syntax around it, is still text
    assert outside_links(text) == "Na\u00efve said or here not a link and https bare example x"
    assert in_link("", []).tolist() == []


def test_a_handle_is_left_out_as_a_links_words_are() -> None:
    text = "Thanks @sama and [x](https://x.com/y), mail a@b.co"
    found = split(text)
    data = text.encode("utf-8")
    kept = [
        data[word.first : word.end].decode("utf-8")
        for word, out in zip(found, left_out(text, found), strict=True)
        if not out
    ]
    assert kept == ["Thanks", "and", "mail", "a", "co"]  # the word after any @ goes, an address's too
    assert left_out("", []).tolist() == []


def test_a_links_text_may_hold_brackets_and_line_breaks_and_brackets_alone_are_no_link() -> None:
    text = (
        "[a [b] c](https://x.com/1) saw ![alt text](https://x.com/2.png) and [two\nlines](https://x.com/3) "
        "then [sic] (aside) and [@handle] alone, [left\n\nopen](https://x.com/4)"
    )
    # a blank line ends a paragraph, so the last pair of brackets isn't a link's text: its address still is
    assert outside_links(text) == "saw and then sic aside and handle alone left open"


def test_a_token_covers_the_text_since_the_token_before_it() -> None:
    # "hi there": the tokenizer trimmed the space from " there"'s offsets; "é" came as two pieces
    assert token_ends([(0, 2), (3, 8)], "hi there").tolist() == [2, 8]
    assert token_ends([(0, 1), (1, 2), (1, 2)], "aé").tolist() == [1, 3, 3]


def test_tokens_must_reach_the_end_of_the_text() -> None:
    with pytest.raises(ValueError, match="end at character 2 of 8"):
        token_ends([(0, 2)], "hi there")


def test_a_token_inside_a_span_counts_whole_and_a_straddling_token_is_split_by_bytes() -> None:
    ends, losses = np.array([2, 8, 12]), np.array([1.0, 6.0, 4.0])
    # spans: "hi" exactly; bytes 2-5 are half of the second token; bytes 5-12 the rest of it and the third
    spans = loss_between(ends, losses, np.array([0, 2, 5]), np.array([2, 5, 12]))
    assert spans.tolist() == pytest.approx([1.0, 3.0, 7.0])


def test_pieces_of_one_character_count_as_one_token() -> None:
    ends, losses = np.array([1, 3, 3, 4]), np.array([1.0, 2.0, 5.0, 3.0])
    assert loss_between(ends, losses, np.array([1]), np.array([3])).tolist() == pytest.approx([7.0])


def test_token_ends_and_losses_must_match() -> None:
    with pytest.raises(ValueError, match="2 token ends"):
        loss_between(np.array([1, 2]), np.array([1.0]), np.array([0]), np.array([2]))


@given(
    st.lists(st.tuples(st.integers(1, 9), st.floats(0, 50)), min_size=1, max_size=30),
    st.lists(st.integers(0, 300), max_size=20),
)
def test_spans_that_tile_the_text_sum_to_its_whole_loss(
    tokens: list[tuple[int, float]], cuts: list[int]
) -> None:
    ends = np.cumsum([width for width, _ in tokens])
    losses = np.array([loss for _, loss in tokens])
    edges = np.array(sorted({0, int(ends[-1]), *(cut for cut in cuts if cut < ends[-1])}))
    spans = loss_between(ends, losses, edges[:-1], edges[1:])
    assert spans.min() == pytest.approx(max(spans.min(), 0.0))  # none below zero, but for rounding
    assert spans.sum() == pytest.approx(losses.sum())


def whitespace_tokenizer(_hf: str, _revision: str) -> Tokenizer:
    """Splits "# T\\nhi there" into "#", "T", "hi" and "there", leaving the whitespace out of every offset."""
    tokenizer = Tokenizer(models.WordLevel({"#": 0, "T": 1, "hi": 2, "there": 3, "?": 4}, unk_token="?"))
    tokenizer.pre_tokenizer = pre_tokenizers.Whitespace()
    return tokenizer


def save_score(scores: Path, logprobs: list[float], **changed: str) -> None:
    record = {
        "text_sha256": DOCUMENT.sha256,
        "model_config": OPEN_MODEL.spec,
        "scoring": SCORING,
        "logprob": logprobs,
    } | changed
    (scores / DOCUMENT.doc_id).mkdir(parents=True)
    (scores / DOCUMENT.doc_id / f"{OPEN_MODEL.name}.json").write_text(json.dumps(record))


def test_each_word_gets_the_loss_of_its_tokens(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(panel, "tokenizer", whitespace_tokenizer)
    save_score(tmp_path, [-1.0, -2.0, -3.0, -4.0])
    losses = words.word_losses(tmp_path, DOCUMENT, [OPEN_MODEL])
    assert losses.words == [Word(1, 2, 3), Word(3, 4, 6), Word(6, 7, 12)]  # " T", "\nhi", " there"
    assert losses.loss.tolist() == [[2.0, 3.0, 4.0]]  # the "#" token's loss belongs to no word


def test_a_score_of_another_text_or_scorer_is_refused(tmp_path: Path) -> None:
    save_score(tmp_path, [-1.0], scoring="an older scorer")
    with pytest.raises(ValueError, match="rescore it there"):
        words.token_losses(tmp_path, DOCUMENT, OPEN_MODEL)


def test_a_missing_score_says_where_it_looked(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError, match=r"doc/tiny\.json"):
        words.token_losses(tmp_path, DOCUMENT, OPEN_MODEL)


def test_a_tokenizer_that_splits_the_text_differently_than_the_score_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(panel, "tokenizer", whitespace_tokenizer)
    save_score(tmp_path, [-1.0, -2.0])
    with pytest.raises(ValueError, match="4 tokens here, but was scored on 2"):
        words.word_losses(tmp_path, DOCUMENT, [OPEN_MODEL])


def test_saved_word_losses_are_kept_until_the_models_change(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(panel, "tokenizer", whitespace_tokenizer)
    monkeypatch.chdir(tmp_path)
    save_score(tmp_path / "scores", [-1.0, -2.0, -3.0, -4.0])
    losses = words.word_losses(tmp_path / "scores", DOCUMENT, [OPEN_MODEL])
    assert words.cached(DOCUMENT, [OPEN_MODEL]) is None
    words.save(DOCUMENT, [OPEN_MODEL], losses)
    loaded = words.cached(DOCUMENT, [OPEN_MODEL])
    assert loaded is not None
    assert (loaded.words, loaded.loss.tolist()) == (losses.words, losses.loss.tolist())
    assert words.cached(DOCUMENT, []) is None  # another panel: the file no longer answers for it
