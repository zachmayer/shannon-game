from collections.abc import Iterator
from pathlib import Path

import pytest
from everything_is_tokens import inputs
from everything_is_tokens.score import ModelSpec

from shannon_game import hard, questions, words
from shannon_game.guess import Cuts, cache
from shannon_game.questions import DECOY, GUESS, RANDOM, REAL, Candidate

SCORES = {"good": 0.8, "fair": 0.5, "poor": 0.2}


def test_candidates_are_the_real_word_the_distinct_guesses_and_one_random_word() -> None:
    guesses = {"good": "lung", "fair": "lung", "poor": "the"}
    found = questions.candidates("scissure", guesses, SCORES, [], ["the", "lung", "pleura", "the"], seed="a")
    assert sorted(found, key=lambda candidate: candidate.word) == [
        Candidate("lung", GUESS, 2, "good", 0.8),  # the best of the models that guessed it
        Candidate("pleura", RANDOM, 0, "", 0.0),  # the only word of the document not already a candidate
        Candidate("scissure", REAL, 0, "", 0.0),
        Candidate("the", GUESS, 1, "poor", 0.2),
    ]
    assert found == questions.candidates(
        "scissure", guesses, SCORES, [], ["the", "lung", "pleura", "the"], seed="a"
    )
    orders = {
        tuple(c.word for c in questions.candidates("scissure", guesses, SCORES, [], ["pleura"], seed=s))
        for s in "abcdefgh"
    }
    assert len(orders) > 1  # the seed sets the order


def test_decoys_are_the_first_nine_hard_words_no_candidate_matches() -> None:
    wanted = ["Lung", "hilum", "SCISSURE", *(f"word{number}" for number in range(10))]
    found = questions.candidates("scissure", {"good": "lung"}, SCORES, wanted, ["hilum", "pleura"], seed="a")
    # Lung is the guess and SCISSURE the real word, case aside. Of the eleven left, nine are taken.
    assert sorted(candidate.word for candidate in found if candidate.kind == DECOY) == sorted(
        ["hilum", *(f"word{number}" for number in range(8))]
    )
    assert [c.word for c in found if c.kind == RANDOM] == ["pleura"]  # hilum is a decoy already


def test_a_decoy_is_a_hard_word_as_new_to_the_reader_as_the_real_one_its_own_documents_first() -> None:
    own, others = ["Rao", "SURA", "Amodei"], ["Bessent", "Lutnick", "METR"]
    met = {"sura", "metr", "the"}
    found = questions.alike(own, others, met, used=False, seed="a")
    assert found[:2] == ["Rao", "Amodei"]  # in their order, without the one already read
    assert sorted(found[2:]) == ["Bessent", "Lutnick"]
    # a real word the text has already used gets the hard words it has used too
    assert questions.alike(own, others, met, used=True, seed="a") == ["SURA", "METR"]
    orders = {tuple(questions.alike([], others, set(), used=False, seed=seed)) for seed in "abcdefgh"}
    assert len(orders) > 1  # the seed sets the other documents' order


def test_a_handles_decoys_are_handles_and_a_words_are_words() -> None:
    listed = [
        hard.HardWord(doc_id, rank, words.Word(0, 0, 1), 9.0)
        for doc_id, rank in (("a", 1), ("a", 2), ("a", 3), ("b", 1), ("b", 2))
    ]
    texts = ["Rao", "sama", "SURA", "tszzl", "METR"]
    handles = [False, True, False, True, False]
    assert questions.beside(0, listed, texts, handles) == (["SURA"], ["METR"])
    assert questions.beside(1, listed, texts, handles) == ([], ["tszzl"])


def test_a_reader_has_met_every_word_that_ends_by_where_it_stopped() -> None:
    # case folded, and a link's address counts: its words have been read too
    assert questions.read_by("The SURA, [x](https://a.io/Sura)") == [
        (3, "the"),
        (8, "sura"),
        (12, "x"),
        (19, "https"),
        (23, "a"),
        (26, "io"),
        (31, "sura"),
    ]


@pytest.mark.parametrize(
    ("word", "shown"),
    [
        ("patient\u2019s", "patient's"),  # a typographic apostrophe
        ("200\u202fg", "200 g"),  # a narrow no-break space
        ("\u202f2,549.06", "2,549.06"),  # a space at an end
        ("per\xadson", "person"),  # a soft hyphen
        ("\uff11\uff12\uff0c\uff10\uff10\uff10", "12,000"),  # full-width digits and comma
        ("de\u0301ja\u0300", "d\xe9j\xe0"),  # letters and their accents, composed
        ("\u00b9", "1"),  # a superscript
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
        " \u202f1\u00ad2 \u2019 ",
    ],
)
def test_a_normalized_word_is_its_own_normal_form(word: str) -> None:
    once = questions.normalized(word)
    assert questions.normalized(once) == once  # so a model that copies a candidate exactly names it


def test_spellings_that_normalize_alike_are_one_candidate_and_case_tells_two_apart() -> None:
    guesses = {"good": "patient's", "fair": "Patient\u2019s", "poor": "patient\u2019s"}
    found = questions.candidates("patient\u2019s", guesses, SCORES, [], ["the", "patient\u2019s"], seed="a")
    assert sorted(found, key=lambda candidate: candidate.word) == [
        Candidate("Patient's", GUESS, 1, "fair", 0.5),
        Candidate("patient's", REAL, 2, "good", 0.8),  # the real word, however its apostrophe was typed
        Candidate("the", RANDOM, 0, "", 0.0),  # the document's own patient\u2019s is already a candidate
    ]


def test_the_order_shown_doesnt_depend_on_the_open_models_order() -> None:
    forward = {"good": "lung", "fair": "side", "poor": "the"}
    backward = dict(reversed(forward.items()))
    pool = ["the", "lung", "pleura", "side"]
    for seed in "abcdefgh":
        assert questions.candidates("scissure", forward, SCORES, [], pool, seed=seed) == questions.candidates(
            "scissure", backward, SCORES, [], pool, seed=seed
        )


def test_a_guess_that_is_the_real_word_is_the_real_word() -> None:
    found = questions.candidates(
        "lung", {"good": "lung", "poor": "the"}, SCORES, [], ["lung", "the"], seed="a"
    )
    assert sorted(found, key=lambda candidate: candidate.word) == [
        Candidate("lung", REAL, 1, "good", 0.8),
        Candidate("the", GUESS, 1, "poor", 0.2),  # and no random word: the document has no other word
    ]


def test_the_random_word_never_comes_from_a_link() -> None:
    assert questions.pool("See [hi](https://x.com/hi/status/1859302934), hi there") == ["See", "hi", "there"]


def test_questions_are_built_from_cached_guesses_and_read_back(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    document = inputs.Document("web_a", "# T\nhi there you", domain="web")
    other = inputs.Document("web_b", "# U\nzeta hi", domain="web")
    models = [
        inputs.Model(name, f"org/{name}", "abc", "L4", "<s>", False, True, False, 1.0, "bfloat16", False)  # noqa: FBT003 -- its fields
        for name in ("good", "poor")
    ]
    hard.HARD_WORDS.parent.mkdir(parents=True)
    hard.HARD_WORDS.write_text(
        "doc_id,rank,start,first,end,median_loss,before,word\n"
        "web_a,1,6,7,12,6.0,# T hi,there\n"
        "web_a,2,12,13,16,3.0,# T hi there,you\n"
        "web_a,3,3,4,6,2.0,# T,hi\n"
        "web_b,1,3,4,8,5.0,# U,zeta\n"
    )
    questions.OPEN_SCORES.parent.mkdir(parents=True)
    questions.OPEN_SCORES.write_text("model,score\ngood,0.8711106391099773\npoor,0.2\n")

    def says(word: str) -> cache.Guesser:
        def guesser(_spec: ModelSpec, documents: list[Cuts]) -> Iterator[list[str]]:
            return iter([[f" {word} and" for _ in cuts] for _, cuts in documents])

        return guesser

    list(cache.run(models[0], [(document, [6, 12])], says("there")))
    list(cache.run(models[1], [(document, [6])], says("T")))  # the second hard word isn't guessed yet
    (built,) = questions.build([document, other], models)
    assert (built.doc_id, built.start) == ("web_a", 6)
    assert {(c.word, c.kind, c.models, c.best_model) for c in built.candidates} == {
        ("there", REAL, 1, "good"),
        ("T", GUESS, 1, "poor"),
        ("you", DECOY, 0, ""),  # its document's other hard word that the text hasn't used yet
        ("zeta", DECOY, 0, ""),  # another document's hard word
        ("hi", RANDOM, 0, ""),  # a hard word too, but already read: the one word left to draw
    }
    questions.write([built])
    assert questions.read() == [built]  # scores are kept exact, so two open models never tie by rounding
