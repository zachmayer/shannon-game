from pathlib import Path

import pytest
from stand_ins import OPEN_MODEL, post, whitespace_tokenizer

from shannon_game import month, phrases, questions
from shannon_game.month import Document
from shannon_game.phrases import Phrase
from shannon_game.questions import COUNT, WRITTEN, Question
from shannon_game.samples import Sample, cache

# 600 different words, none of them the start of another
DOCUMENT = post("web_a", "# T\n" + " ".join(f"word{number}" for number in range(1000, 1600)))
QUESTION = Question("web_a", 950, ("a real one", *(f"one of {number}" for number in range(8)), "elsewhere"))


@pytest.fixture(autouse=True)
def _an_empty_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(month, "tokenizer", whitespace_tokenizer)


def places(document: Document) -> list[Phrase]:
    return phrases.pick(document.doc_id, phrases.find(document.text, whitespace_tokenizer("", "")))


def drawn(*texts: str) -> list[Sample]:
    """A sample of each text, each less likely than the one before."""
    return [Sample(text, " and", -float(number)) for number, text in enumerate(texts)]


EIGHT = drawn(*(f" wrong {number}" for number in range(WRITTEN)))


def test_the_open_models_candidates_are_the_first_eight_different_phrases_it_drew_likeliest_first() -> None:
    samples = [
        Sample(" the second likeliest", " and", -2.0),
        Sample(" The Second, likeliest.", " and", -0.5),  # the same phrase: the first spelling drawn is kept
        Sample(" a Real one", " and", -0.1),  # the real phrase
        *(Sample(f" one of {number}", " and", -float(number)) for number in range(3, 9)),
        Sample(" the likeliest", "\n", -1.0),
        Sample(" drawn after the first eight", " and", -0.1),
    ]
    assert questions.written("a real one,", samples) == [
        "the likeliest",
        "the second likeliest",
        *(f"one of {number}" for number in range(3, 9)),
    ]


def test_a_sample_counts_only_if_it_is_whole_words_and_no_link_or_tag() -> None:
    unusable = [
        Sample(" one that goes", "ing", -1.0),  # its last word goes on
        Sample("ward and so", " on", -1.0),  # the end of the word before
        *drawn(" so @sama said", " two\nlines", " [a](https://b.c)", " see https://a.io", " <b>bold</b>"),
        *drawn(f" caf{chr(0xFFFD)}"),  # it stopped inside a character
    ]
    assert questions.written("a real one", [*unusable, *drawn(" one that counts")]) == ["one that counts"]


def test_the_phrase_from_elsewhere_is_out_of_the_passage_and_unlike_the_others() -> None:
    place = Phrase(2000, 2030)
    before, after = Phrase(1070, 1100), Phrase(2030, 2060)
    shown = [Phrase(1080, 1110), Phrase(1970, 2000)]  # the first starts before the passage and ends in it
    texts = [questions.normalized(DOCUMENT.text[phrase.start : phrase.stop]) for phrase in (before, after)]
    for phrase, text in zip((before, after), texts, strict=True):
        assert questions.elsewhere(DOCUMENT, place, [*shown, phrase], ["another"]) == text
    others = [f"{texts[0].upper()}."]  # the same as one of the two: the other is taken
    assert questions.elsewhere(DOCUMENT, place, [before, after], others) == texts[1]


def test_a_document_has_a_question_at_each_of_its_first_places_and_ten_different_candidates() -> None:
    cache.save(OPEN_MODEL, DOCUMENT, {place.start: EIGHT for place in places(DOCUMENT)})
    built = questions.build([DOCUMENT], OPEN_MODEL)
    assert [question.cut for question in built] == sorted(place.start for place in places(DOCUMENT)[:COUNT])
    for question in built:
        real, *others, other = question.official
        assert DOCUMENT.text[question.cut :].startswith(f" {real} ")
        assert others == [f"wrong {number}" for number in range(WRITTEN)]
        assert f" {other} " in DOCUMENT.text
        assert len({questions.same(candidate) for candidate in question.official}) == WRITTEN + 2
    assert questions.build([DOCUMENT], OPEN_MODEL) == built


def test_a_place_without_eight_phrases_gives_way_to_the_documents_next() -> None:
    listed = places(DOCUMENT)
    samples = {place.start: EIGHT for place in listed}
    samples[listed[1].start] = [*EIGHT[:-1], EIGHT[0]]  # seven different ones
    cache.save(OPEN_MODEL, DOCUMENT, samples)
    asked = [question.cut for question in questions.build([DOCUMENT], OPEN_MODEL)]
    assert asked == sorted(place.start for place in [listed[0], *listed[2 : COUNT + 1]])
    cache.save(OPEN_MODEL, DOCUMENT, {place.start: EIGHT[:-1] for place in listed[COUNT - 1 :]})
    with pytest.raises(ValueError, match=f"at only {COUNT - 2} places of web_a, which needs {COUNT}"):
        questions.build([DOCUMENT], OPEN_MODEL)


def test_the_places_asked_about_before_come_first() -> None:
    listed = places(DOCUMENT)
    cache.save(OPEN_MODEL, DOCUMENT, {place.start: EIGHT for place in listed})
    asked = sorted(place.start for place in listed[-COUNT:])
    questions.write([Question(DOCUMENT.doc_id, cut, ("real",)) for cut in asked])
    built = questions.build([DOCUMENT], OPEN_MODEL)
    assert [question.cut for question in built] == asked
    cache.save(OPEN_MODEL, DOCUMENT, {listed[-1].start: EIGHT[:-1]})  # one lacks eight phrases
    asked = sorted(place.start for place in [listed[0], *listed[-COUNT:-1]])
    assert [question.cut for question in questions.build([DOCUMENT], OPEN_MODEL)] == asked


def test_a_place_the_open_model_hasnt_sampled_at_is_refused(monkeypatch: pytest.MonkeyPatch) -> None:
    listed = places(DOCUMENT)
    cache.save(OPEN_MODEL, DOCUMENT, {place.start: EIGHT for place in listed[1:]})
    with pytest.raises(ValueError, match=f"no current samples of web_a at {listed[0].start}: make samples"):
        questions.build([DOCUMENT], OPEN_MODEL)
    cache.save(OPEN_MODEL, DOCUMENT, {listed[0].start: EIGHT})
    assert len(questions.build([DOCUMENT], OPEN_MODEL)) == COUNT
    monkeypatch.setattr(cache, "SAMPLING", "other settings")  # samples drawn another way don't count
    with pytest.raises(ValueError, match="make samples"):
        questions.build([DOCUMENT], OPEN_MODEL)


def test_every_model_is_shown_the_candidates_in_one_shuffled_order() -> None:
    assert sorted(QUESTION.shown) == sorted(QUESTION.official)
    assert QUESTION.shown == Question("web_a", 950, QUESTION.official[::-1]).shown  # whatever is the real one
    assert len({tuple(Question("web_a", cut, QUESTION.official).shown) for cut in range(900, 910)}) > 1


def test_the_file_lists_each_questions_candidates_in_the_official_order_and_reads_back() -> None:
    other = Question("web_b", 900, QUESTION.official[::-1])
    questions.write([QUESTION, other])
    rows = questions.CANDIDATES.read_text().splitlines()
    assert rows[:3] == ["doc_id,cut,rank,candidate", "web_a,950,1,a real one", "web_a,950,2,one of 0"]
    assert questions.read() == [QUESTION, other]


def test_candidates_that_differ_only_in_case_or_punctuation_are_the_same() -> None:
    assert questions.same("The setup,") == questions.same("the setup.") == "the setup"
    assert questions.same("set-up") != questions.same("set up")  # a space still tells two apart
    assert questions.same("Huang's") == "huangs"


@pytest.mark.parametrize(
    ("phrase", "shown"),
    [
        ("patient\u2019s", "patient's"),  # a typographic apostrophe
        ("\u201cloaded\u201d.", "'loaded'."),  # typographic quotation marks
        ('"loaded".', "'loaded'."),  # double ones, which OpenAI's API rejects in an answer's choices
        ("200\u202fg", "200 g"),  # a narrow no-break space
        ("\u202f2,549.06", "2,549.06"),  # a space at an end
        ("per\xadson", "person"),  # a soft hyphen
        ("\uff11\uff12\uff0c\uff10\uff10\uff10", "12,000"),  # full-width digits and comma
        ("de\u0301ja\u0300", "d\xe9j\xe0"),  # letters and their accents, composed
        ("\xb9", "1"),  # a superscript
        ("WinPR", "WinPR"),  # case is kept
    ],
)
def test_a_phrase_is_normalized_to_what_a_reader_sees(phrase: str, shown: str) -> None:
    assert questions.normalized(phrase) == shown


@pytest.mark.parametrize(
    "phrase",
    [
        "e\u200d\u0301",  # a joiner between a letter and its accent
        "\u0149o",  # one character that folds to an apostrophe and a letter
        " \u202f1\xad2 \u2019 ",
    ],
)
def test_a_normalized_phrase_is_its_own_normal_form(phrase: str) -> None:
    once = questions.normalized(phrase)
    assert questions.normalized(once) == once  # so a model that copies a candidate exactly names it
