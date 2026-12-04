import asyncio
from datetime import date
from pathlib import Path

import pytest
from everything_is_tokens import inputs
from pydantic_ai import CachePoint, models
from pydantic_ai.messages import ModelMessage, ModelResponse, ToolCallPart
from pydantic_ai.models.function import AgentInfo, FunctionModel

from shannon_game import answers
from shannon_game.closed import ClosedModel, Usage
from shannon_game.questions import GUESS, RANDOM, REAL, Candidate, Question

models.ALLOW_MODEL_REQUESTS = False  # no test may call an API

DOCUMENT = inputs.Document("web_a", "# T\nhi there you", published="2026-11-17T00:00:00+00:00", domain="web")
CANDIDATES = [
    Candidate("you", GUESS, 1, "good", 0.8),
    Candidate("there", REAL, 0, "", 0.0),
    Candidate("T", RANDOM, 0, "", 0.0),
]
FIRST, SECOND = Question("web_a", 6, CANDIDATES), Question("web_a", 12, CANDIDATES[:2])
MODEL = ClosedModel("claude", "anthropic:claude", date(2026, 9, 1), 4.0, 0.2, 5.0, 20.0)


def test_a_prompt_is_the_text_before_the_word_then_the_candidates() -> None:
    assert answers.prompt(DOCUMENT.text, FIRST) == [
        "<document>\n# T\nhi\n</document>\n<candidates>\n"
        '<candidate number="1">you</candidate>\n<candidate number="2">there</candidate>\n'
        '<candidate number="3">T</candidate>\n</candidates>'
    ]


def test_a_cached_prompt_is_the_same_text_split_where_earlier_questions_stopped() -> None:
    parts = answers.prompt(DOCUMENT.text, SECOND, [6], cache_point=True)
    assert parts[:2] == ["<document>\n# T\nhi", " there"]
    assert isinstance(parts[2], CachePoint)
    assert ["".join(part for part in parts if isinstance(part, str))] == answers.prompt(DOCUMENT.text, SECOND)


def ranks(*replies: list[int]) -> FunctionModel:
    """A model that answers with each reply in turn, then repeats the last."""
    left = list(replies)

    def reply(_messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
        ranking = left.pop(0) if len(left) > 1 else left[0]
        return ModelResponse(parts=[ToolCallPart(info.output_tools[0].name, {"ranking": ranking})])

    return FunctionModel(reply)


def test_an_answer_that_isnt_a_full_ranking_is_asked_again() -> None:
    ranking, error, usage = asyncio.run(answers.ask(answers.asker(ranks([1, 1, 2], [2, 1, 3])), ["x"], 3))
    assert (ranking, error, usage.requests) == ([2, 1, 3], "", 2)


def test_a_model_that_never_gives_a_full_ranking_has_none() -> None:
    ranking, error, usage = asyncio.run(answers.ask(answers.asker(ranks([1, 2])), ["x"], 3))
    assert ranking is None
    assert error.startswith("UnexpectedModelBehavior")
    assert usage.requests == 1 + answers.AGAIN


def test_a_documents_answers_are_saved_and_only_changed_questions_are_asked_again(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    assert asyncio.run(answers.ask_document(answers.asker(ranks([2, 1, 3])), MODEL, DOCUMENT, [FIRST])) == 1
    found = answers.cached(DOCUMENT, MODEL)
    assert found[6].ranking == [2, 1, 3]
    assert (found[6].candidates, found[6].error, found[6].requests) == (["you", "there", "T"], "", 1)
    assert isinstance(found[6].usage, Usage)
    assert found[6].usage.input_tokens > 0
    documents = {"web_a": DOCUMENT}
    assert list(answers.unanswered(MODEL, documents, [FIRST, SECOND])) == [SECOND]
    # the same question with other candidates is a new question
    changed = Question("web_a", 6, CANDIDATES[:2])
    assert list(answers.unanswered(MODEL, documents, [changed])) == [changed]
    again = asyncio.run(
        answers.ask_document(answers.asker(ranks([1, 2])), MODEL, DOCUMENT, [changed, SECOND])
    )
    assert again == len([changed, SECOND])
    assert list(answers.unanswered(MODEL, documents, [changed, SECOND])) == []


def test_a_runs_rough_cost_reads_a_token_per_three_bytes_and_writes_a_thousand_per_answer() -> None:
    expected = (6 / 3 * 4.0 + answers.ROUGH_OUTPUT * 20.0) / 1_000_000
    assert answers.rough_usd(MODEL, [FIRST]) == pytest.approx(expected)
