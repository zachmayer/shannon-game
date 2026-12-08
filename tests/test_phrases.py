from itertools import combinations

import pytest
from stand_ins import whitespace_tokenizer

from shannon_game import phrases
from shannon_game.phrases import PASSAGE, PLACES, Phrase

TOKENIZER = whitespace_tokenizer("", "")  # a token is a word, with the space before it, or punctuation
FOUND = [Phrase(start, start + 30) for start in range(PASSAGE, 6000, 5)]


def test_a_phrase_is_six_tokens_that_make_whole_words_on_one_line(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(phrases, "PASSAGE", 0)
    text = "# A title\n\none two three four five six seven eight. nine @sama ten"
    assert [text[phrase.start : phrase.stop] for phrase in phrases.find(text, TOKENIZER)] == [
        " two three four five six seven",
        " four five six seven eight.",  # not " three four five six seven eight": a period follows it
        " five six seven eight. nine",  # and none that holds the handle
    ]


@pytest.mark.parametrize(
    ("written", "after", "expected"),
    [
        (" the real one,", " and", True),
        (" the real one.", "\n", True),  # the end of a line ends a word too
        (" the real on", "es", False),  # the last word goes on
        (" the real one", "", False),  # nothing shows whether it does
        ("the real one", " and", False),  # no space before it: the end of the word before
        ("  the real one", " and", False),
        (" the\nreal one", " and", False),  # two lines
        (" ...", " and", False),  # no letter or digit
        (" so @sama said", " and", False),  # a handle
        (" in <12 months", " and", False),  # what could pass for a tag
        (" see https://a.io", " and", False),  # a link
    ],
)
def test_whole_words_run_from_a_space_to_a_space(*, written: str, after: str, expected: bool) -> None:
    assert phrases.whole_words(written, after) is expected


def test_a_phrase_has_a_whole_passage_before_it() -> None:
    assert min(phrase.start for phrase in phrases.find("one two " * 300, TOKENIZER)) >= PASSAGE
    assert phrases.find("one two " * 100, TOKENIZER) == []


def test_a_documents_places_are_random_phrases_and_none_overlaps_another() -> None:
    places = phrases.pick("web_a", FOUND)
    assert len(places) == PLACES
    assert set(places) <= set(FOUND)
    assert not any(one.overlaps(other) for one, other in combinations(places, 2))
    assert phrases.pick("web_b", FOUND) != places
    assert phrases.pick("web_a", FOUND[:2]) in ([FOUND[0]], [FOUND[1]])  # the two overlap


def test_a_documents_places_are_always_the_same_ones() -> None:
    # what is sampled and asked at them is paid for, so a change to how they are picked should fail here
    assert [place.start for place in phrases.pick("web_a", FOUND)[:5]] == [4310, 1070, 5160, 4030, 5905]


def test_phrases_side_by_side_dont_overlap() -> None:
    assert Phrase(10, 20).overlaps(Phrase(19, 30))
    assert not Phrase(10, 20).overlaps(Phrase(20, 30))
