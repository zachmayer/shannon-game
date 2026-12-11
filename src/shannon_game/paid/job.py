"""One run of a customer's job, in memory: places picked at random in their texts, Gemma's samples there, the
questions they make, every panel model's answers, the scores, and the chart. Nothing is written anywhere."""

import asyncio
import hashlib
import random
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from itertools import batched

import numpy as np
import pandas as pd
from tokenizers import Tokenizer

from shannon_game import phrases, score
from shannon_game.answers.engine import prompt
from shannon_game.closed import ClosedModel, Usage
from shannon_game.paid.link import Chart
from shannon_game.paid.panel import MONTH, QUESTIONS
from shannon_game.phrases import Phrase
from shannon_game.questions import WRITTEN, Question, elsewhere, normalized, written
from shannon_game.samples import CONTEXT, Sample

SPARES = 100  # places picked beyond QUESTIONS, for those where Gemma's samples hold too few phrases
PLACES = QUESTIONS + SPARES
WINDOW = 10 * CONTEXT  # characters before a place that Gemma reads: CONTEXT tokens of nearly any text
CHUNK = 30  # places in one request to Gemma
AT_ONCE = 48  # answers being asked for at a time


@dataclass(frozen=True)
class Reply:
    ranking: list[str] | None  # None if the model gave no ranking
    usage: Usage


# What a run calls: Gemma, with the text before each place, for its samples there; and a model, with a prompt
# and the candidates it shows, for its reply.
Sampler = Callable[[list[str]], Awaitable[list[list[Sample]]]]
Asker = Callable[[ClosedModel, str, list[str]], Awaitable[Reply]]


class Failed(Exception):  # noqa: N818 -- it reads as what happened to the run
    """A run that can't succeed, and why, in sentences for the customer. It quotes none of their text."""


@dataclass(frozen=True)
class Corpus:
    texts: list[str]
    found: list[list[Phrase]]  # each text's phrases
    places: list[tuple[int, Phrase]]  # up to PLACES: a text's index and a phrase in it, in the order picked


def corpus(texts: list[str], tokenizer: Tokenizer) -> Corpus:
    """The texts, and PLACES of their phrases, or fewer if they hold fewer, picked at random across them all,
    none overlapping another. A longer text holds more phrases, so it gets more places. The draw is seeded
    with the texts, so the same texts uploaded again are asked the same questions."""
    found = [phrases.find(text, tokenizer) for text in texts]
    pool = [(index, phrase) for index, listed in enumerate(found) for phrase in listed]
    seed = hashlib.sha256("\0".join(texts).encode()).hexdigest()  # a text holds no NUL
    random.Random(seed).shuffle(pool)  # noqa: S311 -- a reproducible shuffle, not a secret
    taken: list[list[Phrase]] = [[] for _ in texts]
    places: list[tuple[int, Phrase]] = []
    for index, phrase in pool:
        if len(places) == PLACES:
            break
        if not any(phrase.overlaps(other) for other in taken[index]):
            taken[index].append(phrase)
            places.append((index, phrase))
    return Corpus(texts, found, places)


async def run(
    corpus: Corpus, models: list[ClosedModel], sample: Sampler, ask: Asker, progress: Callable[[str], None]
) -> Chart:
    """The customer's chart: every model's answers to QUESTIONS questions at the corpus's places. Failed if
    Gemma's samples make too few questions."""
    windows = [
        corpus.texts[index][max(0, place.start - WINDOW) : place.start] for index, place in corpus.places
    ]
    progress(f"Gemma 4 is writing alternatives at {len(windows)} places in your text")
    samples: list[list[Sample]] = []
    for chunk in batched(windows, CHUNK):
        samples += await sample(list(chunk))
        progress(f"Gemma 4 has written alternatives at {len(samples)} of {len(windows)} places")
    asked = questions(corpus, samples)
    if len(asked) < QUESTIONS:
        msg = (
            f"Gemma's alternatives made {len(asked)} of the {QUESTIONS} questions a chart needs. More text, "
            "or text that varies more, makes more."
        )
        raise Failed(msg)
    prompts = [prompt(question, corpus.texts[int(question.doc_id)]) for question in asked]
    replies = await answers(asked, prompts, models, ask, progress)
    return chart(asked, models, replies, len(corpus.texts))


def questions(corpus: Corpus, samples: list[list[Sample]]) -> list[Question]:
    """The first QUESTIONS places, in the order picked, where Gemma's samples hold WRITTEN different phrases
    and the text another, each a question. A question's doc_id is its text's index."""
    built: list[Question] = []
    for (index, place), drawn in zip(corpus.places, samples, strict=True):
        if len(built) == QUESTIONS:
            break
        text = corpus.texts[index]
        real = normalized(text[place.start : place.stop])
        others = written(real, drawn)
        if len(others) == WRITTEN:
            other = elsewhere(str(index), text, place, corpus.found[index], [real, *others])
            if other is not None:
                built.append(Question(str(index), place.start, (real, *others, other)))
    return built


async def answers(
    asked: list[Question],
    prompts: list[str],
    models: list[ClosedModel],
    ask: Asker,
    progress: Callable[[str], None],
) -> list[list[Reply]]:
    """Each model's reply to each question: a row a question, a column a model. They are asked question by
    question, every model in turn, so that each lab's share of the work is spread across the run. The first
    failure stops the rest."""
    gate = asyncio.Semaphore(AT_ONCE)
    total, done = len(asked) * len(models), 0

    async def one(model: ClosedModel, question: Question, text: str) -> Reply:
        nonlocal done
        async with gate:
            reply = await ask(model, text, question.shown)
        done += 1
        if done % 100 == 0 or done == total:
            progress(f"The models have given {done:,} of {total:,} answers")
        return reply

    try:
        async with asyncio.TaskGroup() as group:
            tasks = [
                [group.create_task(one(model, question, text)) for model in models]
                for question, text in zip(asked, prompts, strict=True)
            ]
    except ExceptionGroup as failures:  # the first failure, as itself: it cancelled the rest
        raise failures.exceptions[0] from None
    return [[task.result() for task in row] for row in tasks]


def chart(
    asked: list[Question], models: list[ClosedModel], replies: list[list[Reply]], documents: int
) -> Chart:
    """The chart of the replies: each model's mean score, the interval of resampled questions, and its cost
    per 1,000 questions at list prices."""
    scores = np.array(
        [
            [score.score(score.ranks(question, reply.ranking)) for reply in row]
            for question, row in zip(asked, replies, strict=True)
        ]
    )
    # A model at a time: every model's DRAWS resamplings at once would take 600 MB.
    ends = [score.intervals(scores[:, [column]]) for column in range(len(models))]
    usd = [sum(model.usd(row[column].usage) for row in replies) for column, model in enumerate(models)]
    table = pd.DataFrame(
        {
            "lab": [model.lab for model in models],
            "usd_per_1000": [1000 * spent / len(asked) for spent in usd],
            "score": scores.mean(axis=0),
            "low": [float(low[0]) for low, _ in ends],
            "high": [float(high[0]) for _, high in ends],
        },
        index=[model.name for model in models],
    )
    return Chart(MONTH, documents, len(asked), table)
