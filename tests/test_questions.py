from collections.abc import Iterator
from pathlib import Path

import pytest
from everything_is_tokens import inputs
from everything_is_tokens.score import ModelSpec

from shannon_game import picks, questions
from shannon_game.questions import REAL, SAMPLED, Candidate, Question
from shannon_game.sample import SAMPLING, Cuts, Sampling, cache
from shannon_game.words import Word

MODEL = inputs.Model("m", "org/m", "abc", "L4", "<s>", False, True, False, 1.0, "bfloat16", False)  # noqa: FBT003 -- its fields


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("lung, and then", "lung,"),  # the punctuation written against a word comes with it
        ("  lung\nand", "lung"),  # any whitespace ends a word, and whitespace before it is no part of it
        ("Huang\u2019s chips", "Huang's"),  # normalized, as every candidate is
        ("lung", None),  # nothing after it: the word may be unfinished
        ("lung and th", "lung"),  # only the last word may be unfinished
        ("", None),
        ("[lung](https://a.io) and", None),  # link syntax
        ("see](https://a.io) and", None),
        ("https://a.io and", None),
    ],
)
def test_a_first_word_runs_to_the_next_whitespace(text: str, expected: str | None) -> None:
    assert questions.first_word(text) == expected


@pytest.mark.parametrize(
    ("written", "spaced", "expected"),
    [
        (" lung, and", True, True),  # a space, the word, then more: the model wrote past it
        ("\n\nThe end", True, True),  # any whitespace counts as the space before
        ("Figure 2).", False, True),  # no space before the real word, none before this one
        ("ward lung", True, False),  # no space where the real word has one: the end of the word before
        (" see Figure", False, False),  # a space where the real word has none
        (", and then", True, False),  # punctuation first: the model wasn't writing a word here
        (" lung", True, False),  # the word may be unfinished: nothing follows it
        (" caf\ufffd", True, False),  # the last token stopped inside a character
        ("", True, False),
        (" 東京 is", True, True),  # text written without spaces is one word
        (" don't know", True, True),
    ],
)
def test_a_continuation_counts_if_it_begins_a_word_where_the_real_word_begins(
    *, written: str, spaced: bool, expected: bool
) -> None:
    assert questions.begins_a_word(written, spaced=spaced) is expected


def test_candidates_that_differ_only_in_case_or_punctuation_are_one() -> None:
    assert questions.same("Setup,") == questions.same("setup.") == "setup"
    assert questions.same("set-up") != questions.same("set up")  # a space still tells two apart
    assert questions.same("Huang's") == "huangs"


def test_candidates_are_the_real_word_and_the_first_nine_distinct_sampled_words() -> None:
    sampled = ["lung", "Lung.", "scissure,", "the", *(f"word{number}" for number in range(12)), "heart"]
    found = questions.candidates("scissure", sampled, seed="a")
    assert found is not None
    assert sorted(found, key=lambda candidate: candidate.word) == sorted(
        [
            Candidate("scissure", REAL),  # once: the sample that wrote it adds nothing
            Candidate("lung", SAMPLED),  # the first spelling met is the one kept
            Candidate("the", SAMPLED),
            *(Candidate(f"word{number}", SAMPLED) for number in range(7)),  # nine others in all
        ],
        key=lambda candidate: candidate.word,
    )
    assert found == questions.candidates("scissure", sampled, seed="a")
    orders = {
        tuple(candidate.word for candidate in questions.candidates("scissure", sampled, seed=seed) or [])
        for seed in "abcdefgh"
    }
    assert len(orders) > 1  # the seed sets the order


def test_the_order_shown_doesnt_depend_on_the_order_the_samples_were_drawn_in() -> None:
    for seed in "abcdefgh":
        assert questions.candidates("scissure", ["lung", "the", "side"], seed=seed) == questions.candidates(
            "scissure", ["side", "lung", "the"], seed=seed
        )


def test_a_word_with_fewer_than_three_other_candidates_has_no_question() -> None:
    assert questions.candidates("scissure", ["lung", "Lung", "the", "Scissure."], seed="a") is None
    assert questions.candidates("scissure", ["lung", "the", "side"], seed="a") is not None


def test_a_question_is_made_from_the_samples_that_begin_a_word_where_the_real_one_does() -> None:
    data = b"# T\nhi there, you"
    there = Word(6, 7, 12)  # " there": whitespace comes before it
    samples = [
        " folks, and",
        " all of",
        "tory is",  # the end of the word before
        ", and so",  # punctuation first
        " there is",  # the real word
        " friend",  # may be unfinished
        " [you](https://a.io) too",  # link syntax
        " Folks. And",  # folks again
        " everyone here",
    ]
    made = questions.question("doc", there, data, samples)
    assert isinstance(made, Question)
    assert (made.doc_id, made.start) == ("doc", 6)
    assert sorted((candidate.word, candidate.kind) for candidate in made.candidates) == [
        ("all", SAMPLED),
        ("everyone", SAMPLED),
        ("folks,", SAMPLED),
        ("there,", REAL),  # the real word, with the comma written against it
    ]
    assert questions.question("doc", there, data, samples[:4]) == questions.TOO_FEW
    # the text's last word: nothing shows where it ends
    assert questions.question("doc", Word(13, 14, 17), data, samples) == questions.NO_REAL_WORD


@pytest.mark.parametrize(
    ("word", "shown"),
    [
        ("patient\u2019s", "patient's"),  # a typographic apostrophe
        ("loaded\u201d.", 'loaded".'),  # a typographic quotation mark
        ("200\u202fg", "200 g"),  # a narrow no-break space
        ("\u202f2,549.06", "2,549.06"),  # a space at an end
        ("per\xadson", "person"),  # a soft hyphen
        ("\uff11\uff12\uff0c\uff10\uff10\uff10", "12,000"),  # full-width digits and comma
        ("de\u0301ja\u0300", "d\xe9j\xe0"),  # letters and their accents, composed
        ("\xb9", "1"),  # a superscript
        ("WinPR", "WinPR"),  # case is kept
    ],
)
def test_a_word_is_normalized_to_what_a_reader_sees(word: str, shown: str) -> None:
    assert questions.normalized(word) == shown


@pytest.mark.parametrize(
    "word",
    [
        "e\u200d\u0301",  # a joiner between a letter and its accent
        "\u0149o",  # one character that folds to an apostrophe and a letter
        " \u202f1\xad2 \u2019 ",
    ],
)
def test_a_normalized_word_is_its_own_normal_form(word: str) -> None:
    once = questions.normalized(word)
    assert questions.normalized(once) == once  # so a model that copies a candidate exactly names it


def test_questions_read_only_the_samples_drawn_under_the_settings_that_were_paid_for() -> None:
    sampler = "sampler 1, 4000 tokens before, 24 new, 32 samples, temperature 1.0, seed 0"
    assert SAMPLING.settings.endswith(f"; {sampler}")


def write_picks(rows: list[str]) -> None:
    picks.PICKED.parent.mkdir(parents=True)
    picks.PICKED.write_text(
        "doc_id,rank,start,first,end,better_bits,worse_bits,before,word\n" + "\n".join(rows) + "\n"
    )


def says(*words: str) -> cache.Sampler:
    """A sampler whose samples at every cut begin with these words, one each, in turn."""

    def sampler(_spec: ModelSpec, documents: list[Cuts], sampling: Sampling) -> Iterator[list[list[str]]]:
        drawn = [f" {words[number % len(words)]} and" for number in range(sampling.samples)]
        return iter([[drawn for _ in cuts] for _, cuts in documents])

    return sampler


def test_questions_are_built_from_the_cached_samples_and_read_back(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    document = inputs.Document("web_a", "# T\nhi there you all", domain="web")
    write_picks(["web_a,1,6,7,12,1.0,9.0,# T hi,there", "web_a,2,12,13,16,1.0,5.0,# T hi there,you"])
    with pytest.raises(ValueError, match="m has no current samples at byte 6 of web_a: run make samples"):
        questions.build([document], MODEL)
    list(cache.run(MODEL, [(document, [6])], SAMPLING, says("folks", "all", "there", "everyone")))
    list(cache.run(MODEL, [(document, [12])], SAMPLING, says("you", "folks")))  # one other word: too few
    built, skipped = questions.build([document], MODEL)
    assert dict(skipped) == {questions.TOO_FEW: 1}
    (made,) = built
    assert (made.doc_id, made.start) == ("web_a", 6)
    assert {(candidate.word, candidate.kind) for candidate in made.candidates} == {
        ("there", REAL),
        ("folks", SAMPLED),
        ("all", SAMPLED),
        ("everyone", SAMPLED),
    }
    questions.write(built)
    assert questions.CANDIDATES.read_text().splitlines()[0] == "doc_id,start,number,word,kind"
    assert questions.read() == built
    # samples drawn under other settings are not the questions' samples
    other = Sampling(samples=4, new_tokens=24, temperature=1.0)
    monkeypatch.setattr(cache, "SAMPLES", tmp_path / "other")
    list(cache.run(MODEL, [(document, [6, 12])], other, says("folks", "all", "there", "everyone")))
    with pytest.raises(ValueError, match="run make samples"):
        questions.build([document], MODEL)
