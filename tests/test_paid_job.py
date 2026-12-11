import asyncio
from collections import Counter

import pytest
from stand_ins import PANEL, USAGE, gemma_writes, panel_ranking, whitespace_tokenizer, words

from shannon_game.closed import ClosedModel
from shannon_game.paid import job
from shannon_game.paid.job import PLACES, Corpus, Failed, Reply
from shannon_game.paid.panel import QUESTIONS
from shannon_game.questions import COUNT, WRITTEN, normalized
from shannon_game.samples import Sample

TOKENIZER = whitespace_tokenizer("", "")
TEXTS = [words(2000), words(1500, first=2000), words(1000, first=3500)]


def corpus(texts: list[str] = TEXTS) -> Corpus:
    return job.corpus(texts, TOKENIZER)


async def answer(model: ClosedModel, _prompt: str, shown: list[str]) -> Reply:
    return Reply(panel_ranking(model.name, shown), USAGE)


def run(
    drawn: Corpus, sample: job.Sampler = gemma_writes, ask: job.Asker = answer
) -> tuple[job.Chart, list[str]]:
    said: list[str] = []
    chart = asyncio.run(job.run(drawn, PANEL, sample, ask, said.append))
    return chart, said


def test_a_corpus_has_places_at_random_across_its_texts_none_overlapping_and_the_same_each_time() -> None:
    drawn = corpus()
    assert len(drawn.places) == PLACES
    by_text = Counter(index for index, _ in drawn.places)
    assert set(by_text) == {0, 1, 2}
    assert by_text[0] > by_text[1] > by_text[2]  # the longest text has the most phrases
    for index, place in drawn.places:
        others = [other for at, other in drawn.places if at == index and other != place]
        assert not any(place.overlaps(other) for other in others)
    assert corpus().places == drawn.places
    assert corpus([*TEXTS[:2], words(1000, first=9000)]).places != drawn.places


def test_a_short_corpus_has_as_many_places_as_it_holds() -> None:
    assert 0 < len(corpus([words(1000)]).places) < PLACES


def test_a_run_asks_each_model_every_question_and_charts_its_score_interval_and_cost() -> None:
    chart, said = run(corpus())
    assert (chart.month, chart.documents, chart.questions) == ("2026-11", 3, QUESTIONS)
    models = chart.models
    assert list(models.index) == ["alphabetical", "reverse", "silent"]
    assert list(models["lab"]) == ["Anthropic", "OpenAI", "Google"]
    assert models.at["silent", "score"] == models.at["silent", "low"] == models.at["silent", "high"] == 0
    for name in ("alphabetical", "reverse"):
        assert -1 < models.at[name, "low"] < models.at[name, "score"] < models.at[name, "high"] < 1
    # 100 input tokens and 20 output a question, at the model's list prices per million
    assert models.at["alphabetical", "usd_per_1000"] == pytest.approx(1000 * (100 * 1.0 + 20 * 5.0) / 1e6)
    assert said[0] == f"Gemma 4 is writing alternatives at {PLACES} places in your text"
    assert said[-1] == f"The models have given {3 * QUESTIONS} of {3 * QUESTIONS} answers"


def test_the_questions_are_at_the_first_places_where_gemma_wrote_enough_and_the_text_has_another() -> None:
    drawn = corpus()

    async def sometimes(windows: list[str]) -> list[list[Sample]]:  # too few phrases at every third place
        written = await gemma_writes(windows)
        return [
            samples[:7] if len(window) % 3 == 0 else samples
            for window, samples in zip(windows, written, strict=True)
        ]

    samples = asyncio.run(sometimes([drawn.texts[index][: place.start] for index, place in drawn.places]))
    asked = job.questions(drawn, samples)
    assert len(asked) == QUESTIONS
    kept = [
        (index, place)
        for (index, place), written in zip(drawn.places, samples, strict=True)
        if len(written) == WRITTEN
    ]
    assert [(int(question.doc_id), question.cut) for question in asked] == [
        (index, place.start) for index, place in kept[:QUESTIONS]
    ]
    for question, (index, place) in zip(asked, kept, strict=False):
        assert question.official[0] == normalized(drawn.texts[index][place.start : place.stop])
        assert len(set(question.official)) == COUNT


def test_a_run_whose_samples_make_too_few_questions_fails_saying_how_many() -> None:
    async def seven(windows: list[str]) -> list[list[Sample]]:
        return [samples[:7] for samples in await gemma_writes(windows)]

    with pytest.raises(Failed, match=f"made 0 of the {QUESTIONS} questions"):
        run(corpus(), sample=seven)


def test_a_failed_answer_fails_the_run_as_itself() -> None:
    async def failing(model: ClosedModel, prompt: str, shown: list[str]) -> Reply:
        if model.name == "reverse":
            msg = "the day's ceiling"
            raise Failed(msg)
        return await answer(model, prompt, shown)

    with pytest.raises(Failed, match="ceiling"):
        run(corpus(), ask=failing)
