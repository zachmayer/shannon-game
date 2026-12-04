from collections.abc import Iterator
from pathlib import Path

import pytest
from everything_is_tokens import inputs
from everything_is_tokens.score import ModelSpec

from shannon_game import hard, questions
from shannon_game.guess import Cuts, cache
from shannon_game.questions import GUESS, RANDOM, REAL, Candidate

SCORES = {"good": 0.8, "fair": 0.5, "poor": 0.2}


def test_candidates_are_the_real_word_the_distinct_guesses_and_one_random_word() -> None:
    guesses = {"good": "lung", "fair": "lung", "poor": "the"}
    found = questions.candidates("scissure", guesses, SCORES, ["the", "lung", "pleura", "the"], seed="a")
    assert sorted(found, key=lambda candidate: candidate.word) == [
        Candidate("lung", GUESS, 2, "good", 0.8),  # the best of the models that guessed it
        Candidate("pleura", RANDOM, 0, "", 0.0),  # the only word of the document not already a candidate
        Candidate("scissure", REAL, 0, "", 0.0),
        Candidate("the", GUESS, 1, "poor", 0.2),
    ]
    assert found == questions.candidates(
        "scissure", guesses, SCORES, ["the", "lung", "pleura", "the"], seed="a"
    )
    orders = {
        tuple(c.word for c in questions.candidates("scissure", guesses, SCORES, ["pleura"], seed=s))
        for s in "abcdefgh"
    }
    assert len(orders) > 1  # the seed sets the order


def test_the_order_shown_doesnt_depend_on_the_open_models_order() -> None:
    forward = {"good": "lung", "fair": "side", "poor": "the"}
    backward = dict(reversed(forward.items()))
    pool = ["the", "lung", "pleura", "side"]
    for seed in "abcdefgh":
        assert questions.candidates("scissure", forward, SCORES, pool, seed) == questions.candidates(
            "scissure", backward, SCORES, pool, seed
        )


def test_a_guess_that_is_the_real_word_is_the_real_word() -> None:
    found = questions.candidates("lung", {"good": "lung", "poor": "the"}, SCORES, ["lung", "the"], seed="a")
    assert sorted(found, key=lambda candidate: candidate.word) == [
        Candidate("lung", REAL, 1, "good", 0.8),
        Candidate("the", GUESS, 1, "poor", 0.2),  # and no random word: the document has no other word
    ]


def test_questions_are_built_from_cached_guesses_and_read_back(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    document = inputs.Document("web_a", "# T\nhi there you", domain="web")
    models = [
        inputs.Model(name, f"org/{name}", "abc", "L4", "<s>", False, True, False, 1.0)  # noqa: FBT003 -- its fields
        for name in ("good", "poor")
    ]
    hard.HARD_WORDS.parent.mkdir(parents=True)
    hard.HARD_WORDS.write_text(
        "doc_id,rank,start,first,end,median_loss,before,word\n"
        "web_a,1,6,7,12,6.0,# T hi,there\n"
        "web_a,2,12,13,16,3.0,# T hi there,you\n"
    )
    questions.OPEN_SCORES.parent.mkdir(parents=True)
    questions.OPEN_SCORES.write_text("model,score\ngood,0.8711106391099773\npoor,0.2\n")

    def says(word: str) -> cache.Guesser:
        def guesser(_spec: ModelSpec, documents: list[Cuts]) -> Iterator[list[str]]:
            return iter([[f" {word} and" for _ in cuts] for _, cuts in documents])

        return guesser

    list(cache.run(models[0], [(document, [6, 12])], says("there")))
    list(cache.run(models[1], [(document, [6])], says("T")))  # the second hard word isn't guessed yet
    (built,) = questions.build([document], models)
    assert (built.doc_id, built.start) == ("web_a", 6)
    assert {(c.word, c.kind, c.models, c.best_model) for c in built.candidates} - {
        ("hi", RANDOM, 0, ""),  # the random word is one of the document's two other words
        ("you", RANDOM, 0, ""),
    } == {("T", GUESS, 1, "poor"), ("there", REAL, 1, "good")}
    assert len(built.candidates) == 3  # noqa: PLR2004 -- the real word, one guess and one random word
    questions.write([built])
    assert questions.read() == [built]  # scores are kept exact, so two open models never tie by rounding
