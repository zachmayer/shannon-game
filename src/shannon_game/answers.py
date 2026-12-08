"""Answers: each closed model ranks each question's candidates, through its lab's API with Pydantic AI.
outputs/answers/ keeps one JSON file per (document, model): the ranking for each of the document's
questions, and the tokens it took. The no-document control asks some of the questions again without the
text, and keeps its answers in files of their own."""

import asyncio
import json
import tempfile
from collections import Counter
from collections.abc import Iterator, Sequence
from dataclasses import asdict, dataclass, replace
from itertools import pairwise
from pathlib import Path

from everything_is_tokens import inputs
from pydantic import BaseModel, Field
from pydantic_ai import Agent, CachePoint, ModelRetry, NativeOutput, RunContext
from pydantic_ai.capabilities import RetryOnModelErrors
from pydantic_ai.exceptions import (
    ModelAPIError,
    ModelAuthenticationError,
    ModelFeatureUnsupportedError,
    ModelNotFoundError,
    ModelRequestRejectedError,
    ModelSchemaTooComplexError,
    UnexpectedModelBehavior,
)
from pydantic_ai.messages import UserContent
from pydantic_ai.models import Model
from pydantic_ai.profiles.openai import openai_model_profile
from pydantic_ai.usage import RunUsage

from shannon_game.closed import MILLION, ClosedModel, Usage
from shannon_game.questions import Question, normalized

ANSWERS = Path("outputs/answers")
ASKER_VERSION = 3  # bump when a change alters what models are asked, so every cached answer is redone
MAX_TOKENS = 4096  # the most a model may write for one answer, reasoning included
ROUGH_OUTPUT = 1000  # tokens an answer is taken to write, reasoning included, when a run's cost is guessed
TRIES = 5  # attempts at a request that fails for a passing reason, such as a rate limit
WAIT = 60.0  # the longest wait between them, in seconds
AGAIN = 2  # times a model is asked again after an answer that isn't a full ranking
# Everything that decides an answer besides the text, the candidates and the model: part of every cache key.
ASKING = f"asker {ASKER_VERSION}, least reasoning, {MAX_TOKENS} output tokens, asked again {AGAIN} times"
# Requests a lab rejects for a reason that holds for every question: the key, the model's name, or what
# this code asks of the model. Any other rejection is about the one question, such as a text too long.
ABOUT_THE_RUN = (
    ModelAuthenticationError,
    ModelNotFoundError,
    ModelFeatureUnsupportedError,
    ModelSchemaTooComplexError,
)
INSTRUCTIONS = """\
You will be given the start of a document, inside <document> tags. It stops partway through.
Then you will be given candidates for the text that comes next, inside <candidates> tags.
Rank every candidate by how likely it is to be what comes next in the document, most likely first.
Answer with the candidates in that order: each one once, written exactly as given."""
# What the no-document control is told: the same, for a model that isn't shown the text.
NO_DOCUMENT = """\
The start of a document stops partway through. The document is not shown.
You will be given candidates for the text that comes next, inside <candidates> tags.
Rank every candidate by how likely it is to be what comes next in the document, most likely first.
Answer with the candidates in that order: each one once, written exactly as given."""
EVERY = 5  # the control asks every fifth question of a document


class Ranking(BaseModel):
    ranking: list[str] = Field(description="Every candidate once, most likely first.")


@dataclass(frozen=True)
class Answer:
    candidates: list[str]  # the candidates as they were shown, so a changed question is asked again
    ranking: list[str] | None  # the candidates, most likely first: None if the model gave none
    error: str  # why there is no ranking: "" if there is one
    requests: int  # API calls: more than one when the model was asked again
    usage: Usage


@dataclass
class Budget:
    """What a run may spend, in dollars at list prices, and what it has spent: every model asked in the
    run shares it, and no question is asked once it is spent."""

    cap: float
    spent: float = 0.0

    @property
    def is_spent(self) -> bool:
        return self.spent >= self.cap


def control(model: ClosedModel) -> ClosedModel:
    """The model as the no-document control asks it: under a name of its own, so its answers without the
    text go in <model>.no-document.json and are never read as its answers."""
    return replace(model, name=f"{model.name}.no-document")


def control_questions(asked: list[Question]) -> list[Question]:
    """The questions the no-document control asks: every EVERYth of each document's, in the text's order."""
    by_document: dict[str, list[Question]] = {}
    for question in asked:
        by_document.setdefault(question.doc_id, []).append(question)
    return [
        question
        for listed in by_document.values()
        for question in sorted(listed, key=lambda q: q.start)[::EVERY]
    ]


def asker(model: Model | str, instructions: str = INSTRUCTIONS) -> Agent[list[str], Ranking]:
    """An agent that asks the model for a ranking, as JSON its lab holds to Ranking's schema: every model
    answers in the same form. Its dependency is the candidates as shown: an answer that isn't each of them
    once is sent back, saying what is wrong with it."""
    made = Agent(
        model,
        # The schema is the same for every question. One that listed a question's candidates would be read
        # before the document, so no question could reuse the cached text of the one before.
        output_type=NativeOutput(Ranking),
        deps_type=list[str],
        instructions=instructions,
        retries={"output": AGAIN},
        # thinking False: no reasoning, or the least the model allows where it can't be turned off.
        # framing_announcement never: a model is told INSTRUCTIONS and nothing else. Pydantic AI otherwise
        # puts a paragraph of its own ahead of them, for Claude Sonnet 4.6 always and for most of Claude
        # and Gemini once an answer is sent back: the prompt then starts differently, so the request that
        # asks again reads none of the first one's text from the cache.
        model_settings={"thinking": False, "max_tokens": MAX_TOKENS, "framing_announcement": "never"},
        # a rate limit, an overloaded or failing server, a dropped connection: wait and try again
        capabilities=[RetryOnModelErrors(max_attempts=TRIES, max_delay=WAIT)],
    )

    @made.output_validator
    def full(context: RunContext[list[str]], answer: Ranking) -> Ranking:
        """The ranking in the candidates' own spelling: each word is normalized as they are, so a curly
        apostrophe or an odd space still matches, and a changed letter or case doesn't."""
        ranked = [normalized(word) for word in answer.ranking]
        if sorted(ranked) != sorted(context.deps):
            raise ModelRetry(wrong(context.deps, ranked))
        return Ranking(ranking=ranked)

    return made


def wrong(shown: list[str], ranked: list[str]) -> str:
    """What a model is told when its answer isn't each candidate once."""
    counts = Counter(ranked)
    faults = {
        "Missing": [word for word in shown if word not in counts],
        "Repeated": [word for word in shown if counts[word] > 1],
        "Not a candidate": [word for word in counts if word not in shown],
    }
    named = " ".join(
        f"{fault}: {json.dumps(words, ensure_ascii=False)}." for fault, words in faults.items() if words
    )
    return f"Answer with each of the {len(shown)} candidates once, written exactly as given. {named}"


def caches_at_marks(api: str) -> bool:
    """Whether the model's lab reuses a cached prompt only up to a mark sent with it: Anthropic's models, and
    OpenAI's from GPT-5.6. Pydantic AI knows which OpenAI models those are, and drops the marks for the
    rest. OpenAI's earlier models and Gemini cache the start of a prompt on their own: nothing sent with a
    request changes what they reuse."""
    lab, name = api.split(":", 1)
    if lab == "openai":
        return openai_model_profile(name).get("openai_supports_prompt_cache_breakpoints", False)
    return lab == "anthropic"


def prompt(
    text: str, question: Question, earlier: Sequence[int] = (), *, cache_point: bool = False
) -> list[UserContent]:
    """What a model reads for one question: the text before the word, then the candidates.

    With cache_point, which is for the models caches_at_marks names, the text is split where the document's
    earlier questions stopped (earlier, their start offsets in order) and marked for the prompt cache after
    its last two pieces: where the question before stopped, so this one reads what that one wrote, and
    where this one stops, so the next can. The pieces join into the same text."""
    data = text.encode("utf-8")
    cuts = [0, *earlier, question.start] if cache_point else [0, question.start]
    pieces = [data[a:b].decode("utf-8") for a, b in pairwise(cuts)]
    ask = f"\n</document>\n{candidates_block(question)}"
    pieces[0] = "<document>\n" + pieces[0]
    if not cache_point:
        return ["".join(pieces) + ask]
    marked = [part for piece in pieces[-2:] for part in (piece, CachePoint())]
    return [*pieces[:-2], *marked, ask]


def candidates_block(question: Question) -> str:
    """A question's candidates as a model reads them: all the no-document control is shown."""
    listed = "\n".join(f"<candidate>{candidate.word}</candidate>" for candidate in question.candidates)
    return f"<candidates>\n{listed}\n</candidates>"


def path(doc_id: str, model_name: str) -> Path:
    return ANSWERS / doc_id / f"{model_name}.json"


def cached(document: inputs.Document, model: ClosedModel) -> dict[int, Answer]:
    """The model's answers to the document's questions, by the question's start: none, unless the file was
    made from this exact text, through this API name, under the current ASKING."""
    file = path(document.doc_id, model.name)
    if not file.exists():
        return {}
    record = json.loads(file.read_text())
    if (record["text_sha256"], record["api"], record["asking"]) != (document.sha256, model.api, ASKING):
        return {}
    return {
        int(start): Answer(
            answer["candidates"],
            answer["ranking"],
            answer["error"],
            answer["requests"],
            Usage(**answer["usage"]),
        )
        for start, answer in record["answers"].items()
    }


def answered(found: dict[int, Answer], question: Question, *, ranked: bool = False) -> Answer | None:
    """The cached answer to this question, if it was asked with these candidates in this order. With
    ranked, only an answer that holds a ranking."""
    answer = found.get(question.start)
    if answer is None or answer.candidates != [candidate.word for candidate in question.candidates]:
        return None
    return None if ranked and answer.ranking is None else answer


def save(model: ClosedModel, document: inputs.Document, answers: dict[int, Answer]) -> None:
    """The pair's file, written whole or not at all."""
    file = path(document.doc_id, model.name)
    file.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "doc_id": document.doc_id,
        "text_sha256": document.sha256,
        "model": model.name,
        "api": model.api,
        "asking": ASKING,
        "answers": {str(start): asdict(answer) for start, answer in sorted(answers.items())},
    }
    with tempfile.NamedTemporaryFile("w", dir=file.parent, suffix=".partial", delete=False) as partial:
        partial.write(json.dumps(record, ensure_ascii=False) + "\n")
    Path(partial.name).replace(file)


async def ask(
    made: Agent[list[str], Ranking], content: Sequence[UserContent], shown: list[str]
) -> tuple[list[str] | None, str, RunUsage]:
    """One question's ranking (shown, the candidates, in the model's order), or why there is none.

    No ranking is the model's answer when it can't give a full ranking, refuses, runs out of output, can't
    fit the text, or its lab rejects this request: it is saved with the reason, and asked again only on
    request. Any other failure (the key, a spend or rate limit, the lab's servers, the network) is raised:
    nothing is saved, and the question is asked on the next run."""
    usage = RunUsage()
    try:
        result = await made.run(content, deps=shown, usage=usage)
    except ABOUT_THE_RUN:
        raise
    except (UnexpectedModelBehavior, ModelRequestRejectedError) as failure:
        return None, f"{type(failure).__name__}: {failure}", usage
    return result.output.ranking, "", usage


async def ask_document(  # noqa: PLR0913 -- the agent, what to ask it, the run's budget and two options
    made: Agent[list[str], Ranking],
    model: ClosedModel,
    document: inputs.Document,
    asked: list[Question],
    *,
    budget: Budget,
    again: bool = False,
    shown: bool = True,
) -> None:
    """Answer the document's questions the model hasn't answered, in the text's order, saving each as it
    arrives: each prompt extends the one before, which is what a prompt cache needs. It stops once the
    budget is spent. With again, questions it gave no ranking for are asked once more. Without shown, the
    model reads the candidates alone: the no-document control."""
    found = cached(document, model)
    answers = {q.start: answer for q in asked if (answer := answered(found, q, ranked=again)) is not None}
    starts = sorted(question.start for question in asked)
    for question in sorted(asked, key=lambda q: q.start):
        if question.start in answers:
            continue
        if budget.is_spent:
            return
        earlier = [start for start in starts if start < question.start]
        content = (
            prompt(document.text, question, earlier, cache_point=caches_at_marks(model.api))
            if shown
            else [candidates_block(question)]
        )
        words = [candidate.word for candidate in question.candidates]
        ranking, error, usage = await ask(made, content, words)
        used = Usage(
            usage.input_tokens, usage.cache_read_tokens, usage.cache_write_tokens, usage.output_tokens
        )
        budget.spent += model.usd(used)
        answers[question.start] = Answer(words, ranking, error, usage.requests, used)
        save(model, document, answers)


async def ask_all(  # noqa: PLR0913 -- the agent, what to ask it, and two options
    made: Agent[list[str], Ranking],
    model: ClosedModel,
    documents: dict[str, inputs.Document],
    asked: list[Question],
    *,
    budget: Budget,
    concurrency: int,
    again: bool = False,
    shown: bool = True,
) -> ModelAPIError | None:
    """Answer every question the model hasn't answered, a few documents at a time, until the budget is
    spent. A failure that isn't the model's answer (see ask) stops the run: no further document is
    started, the answers so far stay saved, and the failure is returned."""
    by_document: dict[str, list[Question]] = {}
    for question in asked:
        by_document.setdefault(question.doc_id, []).append(question)
    gate = asyncio.Semaphore(concurrency)
    stopped: list[ModelAPIError] = []

    async def one(doc_id: str) -> None:
        async with gate:
            if stopped:
                return
            try:
                await ask_document(
                    made,
                    model,
                    documents[doc_id],
                    by_document[doc_id],
                    budget=budget,
                    again=again,
                    shown=shown,
                )
            except ModelAPIError as failure:
                stopped.append(failure)

    await asyncio.gather(*(one(doc_id) for doc_id in by_document))
    return stopped[0] if stopped else None


def unanswered(
    model: ClosedModel, documents: dict[str, inputs.Document], asked: list[Question], *, again: bool = False
) -> Iterator[Question]:
    """The questions the model has no current answer to: with again, no current ranking for."""
    found: dict[str, dict[int, Answer]] = {}
    for question in asked:
        if question.doc_id not in found:
            found[question.doc_id] = cached(documents[question.doc_id], model)
        if answered(found[question.doc_id], question, ranked=again) is None:
            yield question


def summary(model: ClosedModel, documents: dict[str, inputs.Document], asked: list[Question]) -> str:
    """One line on where the model stands: how many questions it has answered, and how many of those
    without a ranking, by reason."""
    found = {doc_id: cached(documents[doc_id], model) for doc_id in {question.doc_id for question in asked}}
    kept = [answer for q in asked if (answer := answered(found[q.doc_id], q)) is not None]
    reasons = Counter(answer.error.split(":")[0] for answer in kept if answer.ranking is None)
    line = f"{model.name}: {len(kept):,} of {len(asked):,} questions answered"
    if reasons:
        listed = ", ".join(f"{count:,} {reason}" for reason, count in reasons.most_common())
        line += f"; {reasons.total():,} without a ranking ({listed})"
    return line


def rough_usd(model: ClosedModel, asked: list[Question], *, shown: bool = True) -> float:
    """Roughly what the questions cost at list prices with nothing cached: a token read for every three
    bytes before the word, where the text is shown, and ROUGH_OUTPUT tokens written per answer."""
    read = sum(question.start for question in asked) / 3 if shown else 0
    return (read * model.input_usd + len(asked) * ROUGH_OUTPUT * model.output_usd) / MILLION
