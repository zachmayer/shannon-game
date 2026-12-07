import json
from collections.abc import Iterator
from pathlib import Path

import pytest
from everything_is_tokens import inputs
from everything_is_tokens.score import ModelSpec

from shannon_game import hard
from shannon_game.guess import GUESSING, Cuts, cache

MODEL = inputs.Model("m", "org/m", "abc", "L4", "<s>", False, True, False, 1.0, "bfloat16", False)  # noqa: FBT003 -- its fields
DOCUMENT = inputs.Document("web_a", "# T\nhi there", domain="web")


@pytest.mark.parametrize(
    ("written", "spaced", "expected"),
    [
        (" lung, and", True, "lung"),  # a space, the word, then more: the model wrote past it
        ("\n\nThe end", True, "The"),  # any whitespace counts as the space before
        ("Figure 2).", False, "Figure"),  # no space before the real word, none before the guess
        ("ward lung", True, None),  # no space where the real word has one: the end of the word before
        (" see Figure", False, None),  # a space where the real word has none
        (", and then", True, None),  # punctuation first: the model wasn't writing a word here
        (" lung", True, None),  # the word may be unfinished: nothing follows it
        (" caf\ufffd", True, None),  # the last token stopped inside a character: the word may be unfinished
        ("", True, None),
        (" 東京 is", True, "東京"),  # text written without spaces is one word
        (" don't know", True, "don"),  # an apostrophe ends a word, as any punctuation does
    ],
)
def test_a_guess_is_the_first_word_written_if_it_starts_as_the_real_word_does(
    *, written: str, spaced: bool, expected: str | None
) -> None:
    assert cache.guess(written, spaced=spaced) == expected


def write_hard_words(rows: list[str]) -> None:
    hard.HARD_WORDS.parent.mkdir(parents=True)
    hard.HARD_WORDS.write_text(
        "doc_id,rank,start,first,end,median_loss,before,word\n" + "\n".join(rows) + "\n"
    )


def echo(_spec: ModelSpec, documents: list[Cuts]) -> Iterator[list[str]]:
    """A guesser that writes the two characters at each cut, then " x."."""
    for text, cuts in documents:
        yield [text.encode()[cut : cut + 2].decode() + " x." for cut in cuts]


def test_a_pilot_asks_about_the_first_documents_of_each_domain(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    write_hard_words(["web_a,1,3,4,6,6.0,# T,hi", "web_a,2,6,7,12,3.0,# T hi,there", "web_b,1,1,2,3,2.0,#,U"])
    second, code = (
        inputs.Document("web_b", "# U", domain="web"),
        inputs.Document("code_a", "# V", domain="code"),
    )
    assert cache.asked([DOCUMENT, second]) == [(DOCUMENT, [3, 6]), (second, [1])]
    assert cache.asked([DOCUMENT, second], per_domain=1) == [(DOCUMENT, [3, 6])]
    with pytest.raises(KeyError):  # a document with no hard words: run make hard
        cache.asked([code])


def test_guesses_are_saved_per_pair_and_only_missing_cuts_are_asked_again(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    assert cache.missing([MODEL], [(DOCUMENT, [3, 6])]) == {MODEL: [(DOCUMENT, [3, 6])]}
    lines = list(cache.run(MODEL, [(DOCUMENT, [3])], echo))
    assert lines == ["m  web_a  h"]  # the model wrote "\nh x.": a line break, the word "h", then more
    record = json.loads(cache.path("web_a", "m").read_text())
    assert record["written"] == {"3": "\nh x."}
    assert (record["text_sha256"], record["guessing"]) == (DOCUMENT.sha256, GUESSING)
    assert cache.missing([MODEL], [(DOCUMENT, [3, 6])]) == {MODEL: [(DOCUMENT, [6])]}
    list(cache.run(MODEL, [(DOCUMENT, [6])], echo))
    assert cache.cached(DOCUMENT, MODEL) == {3: "\nh x.", 6: " t x."}
    assert cache.missing([MODEL], [(DOCUMENT, [3, 6])]) == {}


def test_a_changed_text_or_model_makes_its_guesses_stale(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    list(cache.run(MODEL, [(DOCUMENT, [3])], echo))
    edited = inputs.Document("web_a", "# T\nhi there!", domain="web")
    moved = inputs.Model("m", "org/m", "def", "L4", "<s>", False, True, False, 1.0, "bfloat16", False)  # noqa: FBT003
    assert cache.cached(edited, MODEL) == {}
    assert cache.cached(DOCUMENT, moved) == {}
