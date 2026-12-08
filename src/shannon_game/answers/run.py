"""A run of make answers: closed models are asked the questions they have yet to answer, until the run has
spent its cap."""

import asyncio
from dataclasses import dataclass, replace

from everything_is_tokens.inputs import Document
from pydantic_ai import Agent
from pydantic_ai.exceptions import ModelAPIError

from shannon_game.answers import cache, control, control_questions, engine
from shannon_game.closed import ClosedModel, Usage
from shannon_game.questions import Question, by_document

ROUGH_OUTPUT = 1000  # tokens an answer is taken to write, reasoning included, when a run's cost is guessed


@dataclass
class Run:
    models: list[ClosedModel]
    documents: dict[str, Document]
    questions: list[Question]
    cap: float  # dollars at list prices: no question is asked once the run has spent this
    concurrency: int = 4  # documents asked about at once, per model
    again: bool = False  # also ask the questions a model gave no ranking for
    shown: bool = True  # whether the models read the text: False for the no-document control
    spent: float = 0.0

    def control(self) -> "Run":
        """The no-document control of this run."""
        models = [control(model) for model in self.models]
        return replace(self, models=models, questions=control_questions(self.questions), shown=False)

    def missing(self, model: ClosedModel) -> list[Question]:
        """The questions left to ask the model."""
        return cache.missing(model, self.documents, self.questions, again=self.again)

    def plan(self) -> str:
        """What the run will ask, to read before it starts: the questions left for each model, and roughly
        their cost at list prices with nothing cached, taking a token to be three bytes of text."""
        lines = []
        for model in self.models:
            questions = self.missing(model)
            read = sum(question.cut for question in questions) // 3 if self.shown else 0
            usd = model.usd(Usage(read, 0, 0, ROUGH_OUTPUT * len(questions)))
            lines.append(f"{model.name}: {len(questions):,} questions to ask, roughly ${usd:,.2f}")
        return "\n".join(lines)

    async def ask(self) -> list[str]:
        """Ask every model at once. Returns why questions are left, if any are: each model's failure, and
        the cap if it is spent."""
        instructions = engine.INSTRUCTIONS if self.shown else engine.NO_DOCUMENT
        # All made before any is asked: a lab's key that isn't set stops the run before it spends.
        agents = [engine.make_agent(model.api, instructions) for model in self.models]
        failures = await asyncio.gather(*map(self.ask_model, self.models, agents))
        reasons = [
            f"{model.name}: {type(failure).__name__}: {failure}"
            for model, failure in zip(self.models, failures, strict=True)
            if failure is not None
        ]
        left = sum(len(self.missing(model)) for model in self.models)
        if left and self.spent >= self.cap:
            reasons.append(f"the cap of ${self.cap:,g} is spent, with {left:,} questions left to ask")
        return reasons

    async def ask_model(
        self, model: ClosedModel, agent: Agent[list[str], engine.Ranking]
    ) -> ModelAPIError | None:
        """Ask the model about a few documents at a time. A failure that isn't its answer (engine.ask)
        stops it: no further document is started, and the failure is returned."""
        gate = asyncio.Semaphore(self.concurrency)
        failures: list[ModelAPIError] = []

        async def ask_next(questions: list[Question]) -> None:
            async with gate:
                if failures:
                    return
                try:
                    await self.ask_document(model, agent, questions)
                except ModelAPIError as failure:
                    failures.append(failure)

        await asyncio.gather(*map(ask_next, by_document(self.questions).values()))
        return failures[0] if failures else None

    async def ask_document(
        self, model: ClosedModel, agent: Agent[list[str], engine.Ranking], questions: list[Question]
    ) -> None:
        """Ask the model one document's questions in the text's order, saving each answer as it arrives:
        each prompt extends the one before, which is what a prompt cache needs."""
        document = self.documents[questions[0].doc_id]
        answers = cache.cached(model, self.documents, questions)
        for question in cache.missing(model, self.documents, questions, again=self.again):
            if self.spent >= self.cap:
                return
            if self.shown:
                earlier = [other.cut for other in questions if other.cut < question.cut]
                marks = engine.caches_at_marks(model.api)
                prompt = engine.prompt(document.text, question, earlier, cache_point=marks)
            else:
                prompt = [engine.candidates_block(question)]
            answers[question] = await engine.ask(agent, prompt, question.words)
            self.spent += model.usd(answers[question].usage)
            cache.save(model, document, answers)
