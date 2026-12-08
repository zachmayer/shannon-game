import asyncio
import json
from datetime import date
from pathlib import Path

import pytest
from everything_is_tokens import inputs
from pydantic_ai import CachePoint
from pydantic_ai.exceptions import ModelAuthenticationError, ModelRequestRejectedError
from pydantic_ai.messages import ModelMessage, ModelRequest, ModelResponse, TextPart, UserPromptPart
from pydantic_ai.models.function import AgentInfo, FunctionModel

from shannon_game import answers
from shannon_game.closed import ClosedModel, Usage
from shannon_game.questions import REAL, SAMPLED, Candidate, Question

DOCUMENT = inputs.Document("web_a", "# T\nhi there you", published="2026-11-17T00:00:00+00:00", domain="web")
CANDIDATES = [Candidate("you", SAMPLED), Candidate("there", REAL), Candidate("T", SAMPLED)]
SHOWN = ["you", "there", "T"]
FIRST, SECOND = Question("web_a", 6, CANDIDATES), Question("web_a", 12, CANDIDATES[:2])
MODEL = ClosedModel("claude", "anthropic:claude", date(2026, 9, 1), 4.0, 0.2, 5.0, 20.0)


def plenty() -> answers.Budget:
    """A budget no test's run spends."""
    return answers.Budget(cap=1000.0)


def test_a_prompt_is_the_text_before_the_word_then_the_candidates() -> None:
    assert answers.prompt(DOCUMENT.text, FIRST) == [
        "<document>\n# T\nhi\n</document>\n<candidates>\n"
        "<candidate>you</candidate>\n<candidate>there</candidate>\n<candidate>T</candidate>\n</candidates>"
    ]


def test_a_cached_prompt_is_the_same_text_split_where_earlier_questions_stopped() -> None:
    parts = answers.prompt(DOCUMENT.text, SECOND, [3, 6], cache_point=True)
    assert [part for part in parts if isinstance(part, str)][:3] == ["<document>\n# T", "\nhi", " there"]
    # marked after its last two pieces: where the question before stopped, and where this one does
    assert [isinstance(part, CachePoint) for part in parts] == [False, False, True, False, True, False]
    assert ["".join(part for part in parts if isinstance(part, str))] == answers.prompt(DOCUMENT.text, SECOND)


def test_a_documents_first_question_has_one_piece_to_mark() -> None:
    parts = answers.prompt(DOCUMENT.text, FIRST, cache_point=True)
    assert [isinstance(part, CachePoint) for part in parts] == [False, True, False]


def test_a_prompt_is_marked_for_the_labs_that_cache_only_at_marks() -> None:
    marked = [
        "anthropic:claude-haiku-5-5",
        "anthropic:claude-haiku-4-5-20251001",
        "openai:gpt-6-luna",
        "openai:gpt-5.6-terra",
    ]
    # OpenAI before GPT-5.6, and Gemini, cache a prompt's start on their own
    unmarked = ["openai:gpt-5.5", "openai:o3", "google:gemini-3.8-flash"]
    assert [api for api in (*marked, *unmarked) if answers.caches_at_marks(api)] == marked


def ranks(*replies: list[str], told: list[str] | None = None) -> FunctionModel:
    """A model that answers with each reply in turn, as JSON text, then repeats the last. told collects
    the user turns it was sent after the question: what it is told when an answer is sent back."""
    left = list(replies)

    def reply(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
        assert info.model_request_parameters.output_mode == "native"  # JSON held to a schema, not a tool
        if told is not None:
            told[:] = [
                part.content
                for message in messages[1:]
                if isinstance(message, ModelRequest)
                for part in message.parts
                if isinstance(part, UserPromptPart) and isinstance(part.content, str)
            ]
        ranking = left.pop(0) if len(left) > 1 else left[0]
        return ModelResponse(parts=[TextPart(json.dumps({"ranking": ranking}))])

    return FunctionModel(reply)


def test_an_answer_that_isnt_each_candidate_once_is_sent_back_with_what_is_wrong() -> None:
    told: list[str] = []
    model = ranks(["you", "you", "They"], ["there", "you", "T"], told=told)
    ranking, error, usage = asyncio.run(answers.ask(answers.asker(model), ["x"], SHOWN))
    assert (ranking, error, usage.requests) == (["there", "you", "T"], "", 2)
    (sent_back,) = told
    assert (
        "Answer with each of the 3 candidates once, written exactly as given. "
        'Missing: ["there", "T"]. Repeated: ["you"]. Not a candidate: ["They"].'
    ) in sent_back


def test_an_answer_is_matched_to_the_candidates_as_they_are_normalized() -> None:
    shown = ["I'm", "200 g", "T"]
    # a curly apostrophe, a narrow no-break space and a space at an end are still the candidates
    model = ranks(["I\u2019m", " T", "200\u202fg"])
    ranking, error, usage = asyncio.run(answers.ask(answers.asker(model), ["x"], shown))
    assert (ranking, error, usage.requests) == (["I'm", "T", "200 g"], "", 1)  # saved as the candidates


def test_a_model_that_never_gives_each_candidate_once_has_no_ranking() -> None:
    model = ranks(["There", "you", "T"])  # a change of case is another word
    ranking, error, usage = asyncio.run(answers.ask(answers.asker(model), ["x"], SHOWN))
    assert ranking is None
    assert error.startswith("UnexpectedModelBehavior")
    assert usage.requests == 1 + answers.AGAIN


def test_a_documents_answers_are_saved_and_only_changed_questions_are_asked_again(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    made = answers.asker(ranks(["there", "you", "T"]))
    asyncio.run(answers.ask_document(made, MODEL, DOCUMENT, [FIRST], budget=plenty()))
    found = answers.cached(DOCUMENT, MODEL)
    assert found[6].ranking == ["there", "you", "T"]
    assert (found[6].candidates, found[6].error, found[6].requests) == (SHOWN, "", 1)
    assert isinstance(found[6].usage, Usage)
    assert found[6].usage.input_tokens > 0
    documents = {"web_a": DOCUMENT}
    assert list(answers.unanswered(MODEL, documents, [FIRST, SECOND])) == [SECOND]
    # the same question with other candidates is a new question
    changed = Question("web_a", 6, CANDIDATES[:2])
    assert list(answers.unanswered(MODEL, documents, [changed])) == [changed]
    made = answers.asker(ranks(["there", "you"]))
    asyncio.run(answers.ask_document(made, MODEL, DOCUMENT, [changed, SECOND], budget=plenty()))
    assert list(answers.unanswered(MODEL, documents, [changed, SECOND])) == []
    assert answers.summary(MODEL, documents, [changed, SECOND]) == "claude: 2 of 2 questions answered"


def test_a_documents_questions_are_marked_only_for_a_model_whose_lab_caches_at_marks(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    marks: list[int] = []

    def reply(messages: list[ModelMessage], _info: AgentInfo) -> ModelResponse:
        request = messages[0]
        assert isinstance(request, ModelRequest)
        (asked,) = [part.content for part in request.parts if isinstance(part, UserPromptPart)]
        marks.append(sum(isinstance(piece, CachePoint) for piece in asked))
        return ModelResponse(parts=[TextPart(json.dumps({"ranking": SHOWN}))])

    later = Question("web_a", 12, CANDIDATES)
    gemini = ClosedModel("gemini", "google:gemini", date(2026, 9, 1), 4.0, 0.2, 5.0, 20.0)
    for model in (MODEL, gemini):
        made = answers.asker(FunctionModel(reply))
        asyncio.run(answers.ask_document(made, model, DOCUMENT, [later, FIRST], budget=plenty()))
    assert marks == [1, 2, 0, 0]  # Claude's two questions in the text's order, then Gemini's


def refuses(failure: Exception) -> FunctionModel:
    """A model whose lab answers every request with the failure."""

    def reply(_messages: list[ModelMessage], _info: AgentInfo) -> ModelResponse:
        raise failure

    return FunctionModel(reply)


def test_a_question_a_lab_rejects_is_saved_without_a_ranking_and_asked_again_only_on_request(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    documents = {"web_a": DOCUMENT}
    flagged = answers.asker(refuses(ModelRequestRejectedError("claude", "the prompt was flagged")))
    stopped = asyncio.run(
        answers.ask_all(flagged, MODEL, documents, [FIRST, SECOND], budget=plenty(), concurrency=2)
    )
    assert stopped is None  # no ranking is an answer: the run goes on to the next question
    found = answers.cached(DOCUMENT, MODEL)
    assert [found[start].ranking for start in (6, 12)] == [None, None]
    assert found[6].error.startswith("ModelRequestRejectedError")
    assert list(answers.unanswered(MODEL, documents, [FIRST, SECOND])) == []
    assert list(answers.unanswered(MODEL, documents, [FIRST, SECOND], again=True)) == [FIRST, SECOND]
    assert answers.summary(MODEL, documents, [FIRST, SECOND]) == (
        "claude: 2 of 2 questions answered; 2 without a ranking (2 ModelRequestRejectedError)"
    )
    # asked again on request: the first question gets its ranking, and three words don't fit the second
    asyncio.run(
        answers.ask_document(
            answers.asker(ranks(["there", "you", "T"])),
            MODEL,
            DOCUMENT,
            [FIRST, SECOND],
            budget=plenty(),
            again=True,
        )
    )
    found = answers.cached(DOCUMENT, MODEL)
    assert found[6].ranking == ["there", "you", "T"]
    assert found[12].ranking is None
    assert found[12].error.startswith("UnexpectedModelBehavior")


def test_a_failure_that_isnt_the_models_answer_stops_the_run_and_saves_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    other = inputs.Document("web_b", "# T\nhi there you", published="2026-11-17T00:00:00+00:00", domain="web")
    documents = {"web_a": DOCUMENT, "web_b": other}
    asked = [FIRST, Question("web_b", 6, CANDIDATES)]
    keyless = answers.asker(refuses(ModelAuthenticationError("claude", "the key was refused")))
    stopped = asyncio.run(answers.ask_all(keyless, MODEL, documents, asked, budget=plenty(), concurrency=1))
    assert isinstance(stopped, ModelAuthenticationError)
    assert not answers.ANSWERS.exists()
    assert answers.summary(MODEL, documents, asked) == "claude: 0 of 2 questions answered"


def test_a_runs_rough_cost_reads_a_token_per_three_bytes_and_writes_a_thousand_per_answer() -> None:
    expected = (6 / 3 * 4.0 + answers.ROUGH_OUTPUT * 20.0) / 1_000_000
    assert answers.rough_usd(MODEL, [FIRST]) == pytest.approx(expected)
    # the control reads no text
    assert answers.rough_usd(MODEL, [FIRST], shown=False) == pytest.approx(answers.ROUGH_OUTPUT * 20.0 / 1e6)


def test_no_question_is_asked_once_the_runs_budget_is_spent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    other = inputs.Document("web_b", "# T\nhi there you", published="2026-11-17T00:00:00+00:00", domain="web")
    documents = {"web_a": DOCUMENT, "web_b": other}
    asked = [FIRST, Question("web_a", 12, CANDIDATES), Question("web_b", 6, CANDIDATES)]
    made = answers.asker(ranks(["there", "you", "T"]))
    budget = answers.Budget(cap=1e-9)  # less than any answer costs: the first one spends it
    stopped = asyncio.run(answers.ask_all(made, MODEL, documents, asked, budget=budget, concurrency=1))
    assert stopped is None  # a spent budget is no failure: the next run asks the rest
    assert budget.is_spent
    (answer,) = answers.cached(DOCUMENT, MODEL).values()
    assert budget.spent == pytest.approx(MODEL.usd(answer.usage))  # at list prices, from the tokens reported
    assert list(answers.unanswered(MODEL, documents, asked)) == asked[1:]
    asyncio.run(answers.ask_all(made, MODEL, documents, asked, budget=plenty(), concurrency=1))
    assert list(answers.unanswered(MODEL, documents, asked)) == []


def test_the_control_asks_every_fifth_question_of_each_document_in_the_texts_order() -> None:
    first = [Question("web_a", start, CANDIDATES) for start in (60, 10, 30, 20, 50, 40)]
    second = [Question("web_b", start, CANDIDATES) for start in (5, 6)]
    asked = answers.control_questions([*first, *second])
    assert [(question.doc_id, question.start) for question in asked] == [
        ("web_a", 10),
        ("web_a", 60),
        ("web_b", 5),
    ]


def test_the_control_is_asked_without_the_text_and_its_answers_are_kept_apart(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    documents = {"web_a": DOCUMENT}
    read: list[tuple[str | None, object]] = []

    def reply(messages: list[ModelMessage], _info: AgentInfo) -> ModelResponse:
        request = messages[0]
        assert isinstance(request, ModelRequest)
        (asked,) = [part.content for part in request.parts if isinstance(part, UserPromptPart)]
        read.append((request.instructions, asked))
        return ModelResponse(parts=[TextPart(json.dumps({"ranking": ["you", "there", "T"]}))])

    control = answers.control(MODEL)
    made = answers.asker(FunctionModel(reply), answers.NO_DOCUMENT)
    asyncio.run(
        answers.ask_all(made, control, documents, [FIRST], budget=plenty(), concurrency=1, shown=False)
    )
    listed = "<candidate>you</candidate>\n<candidate>there</candidate>\n<candidate>T</candidate>"
    block = f"<candidates>\n{listed}\n</candidates>"
    assert read == [(answers.NO_DOCUMENT, [block])]  # the candidates alone, and that the text isn't shown
    assert answers.path("web_a", control.name) == Path("outputs/answers/web_a/claude.no-document.json")
    assert answers.cached(DOCUMENT, control)[6].ranking == ["you", "there", "T"]
    assert answers.cached(DOCUMENT, MODEL) == {}  # the model itself has answered nothing
    assert list(answers.unanswered(MODEL, documents, [FIRST])) == [FIRST]
