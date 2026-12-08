import asyncio
import json
from dataclasses import replace
from datetime import date
from pathlib import Path

import pytest
from everything_is_tokens.inputs import Document
from pydantic_ai import CachePoint
from pydantic_ai.exceptions import ModelAuthenticationError, ModelRequestRejectedError
from pydantic_ai.messages import ModelMessage, ModelRequest, ModelResponse, TextPart, UserPromptPart
from pydantic_ai.models.function import AgentInfo, FunctionModel
from stand_ins import candidates, content, labs_answer

from shannon_game.answers import AGAIN, ASKING, Answer, cache, control, control_questions, engine
from shannon_game.answers.run import Run
from shannon_game.closed import ClosedModel, Usage
from shannon_game.questions import Candidate, Kind, Question

DOCUMENTS = {
    doc_id: Document(doc_id, "# T\nhi there you", published="2026-11-17T00:00:00+00:00", domain="web")
    for doc_id in ("web_a", "web_b")
}
TEXT = DOCUMENTS["web_a"].text
WORDS = ["you", "there", "T"]
CANDIDATES = (Candidate("you", Kind.SAMPLED), Candidate("there", Kind.REAL), Candidate("T", Kind.SAMPLED))
FIRST, SECOND = Question("web_a", 6, CANDIDATES), Question("web_a", 12, CANDIDATES[:2])
OTHER = Question("web_b", 6, CANDIDATES)  # another document's
CLAUDE = ClosedModel("claude", "anthropic:claude", date(2026, 9, 1), 4.0, 0.2, 5.0, 20.0)
GEMINI = ClosedModel("gemini", "google:gemini", date(2026, 8, 1), 1.0, 0.1, 1.0, 5.0)
PLENTY = 1000.0  # a cap no test's run spends


@pytest.fixture(autouse=True)
def _an_empty_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)


def test_a_prompt_is_the_text_before_the_word_then_the_candidates() -> None:
    assert engine.prompt(TEXT, FIRST) == [
        "<document>\n# T\nhi\n</document>\n<candidates>\n"
        "<candidate>you</candidate>\n<candidate>there</candidate>\n<candidate>T</candidate>\n</candidates>"
    ]


def test_a_cached_prompt_is_the_same_text_split_where_earlier_questions_stopped() -> None:
    parts = engine.prompt(TEXT, SECOND, [3, 6], cache_point=True)
    assert [part for part in parts if isinstance(part, str)][:3] == ["<document>\n# T", "\nhi", " there"]
    # marked after its last two pieces: where the question before stopped, and where this one does
    assert [isinstance(part, CachePoint) for part in parts] == [False, False, True, False, True, False]
    assert ["".join(part for part in parts if isinstance(part, str))] == engine.prompt(TEXT, SECOND)


def test_a_documents_first_question_has_one_piece_to_mark() -> None:
    parts = engine.prompt(TEXT, FIRST, cache_point=True)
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
    assert [api for api in (*marked, *unmarked) if engine.caches_at_marks(api)] == marked


def replies(*rankings: list[str], sent_back: list[str] | None = None) -> FunctionModel:
    """A model that answers with each ranking in turn, as JSON text, then repeats the last. sent_back
    collects what it is told when an answer is sent back."""
    left = list(rankings)

    def reply(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
        assert info.model_request_parameters.output_mode == "native"  # JSON held to a schema, not a tool
        if sent_back is not None:
            sent_back[:] = [
                part.content
                for message in messages[1:]
                if isinstance(message, ModelRequest)
                for part in message.parts
                if isinstance(part, UserPromptPart) and isinstance(part.content, str)
            ]
        ranking = left.pop(0) if len(left) > 1 else left[0]
        return ModelResponse(parts=[TextPart(json.dumps({"ranking": ranking}))])

    return FunctionModel(reply)


def ask(model: FunctionModel, words: list[str]) -> Answer:
    return asyncio.run(engine.ask(engine.make_agent(model), ["x"], words))


def test_an_answer_that_isnt_each_candidate_once_is_sent_back_with_what_is_wrong() -> None:
    sent_back: list[str] = []
    answer = ask(replies(["you", "you", "They"], ["there", "you", "T"], sent_back=sent_back), WORDS)
    assert (answer.ranking, answer.error, answer.requests) == (["there", "you", "T"], None, 2)
    (told,) = sent_back
    assert (
        "Answer with each of the 3 candidates once, written exactly as given. "
        'Missing: ["there", "T"]. Repeated: ["you"]. Not a candidate: ["They"].'
    ) in told


def test_an_answer_is_matched_to_the_candidates_as_they_are_normalized() -> None:
    # a curly apostrophe, a narrow no-break space and a space at an end are still the candidates
    answer = ask(replies(["I\u2019m", " T", "200\u202fg"]), ["I'm", "200 g", "T"])
    assert (answer.ranking, answer.requests) == (["I'm", "T", "200 g"], 1)  # saved as the candidates


def test_a_model_that_never_gives_each_candidate_once_has_no_ranking() -> None:
    answer = ask(replies(["There", "you", "T"]), WORDS)  # a change of case is another word
    assert answer.ranking is None
    assert answer.error is not None
    assert answer.error.startswith("UnexpectedModelBehavior")
    assert answer.requests == 1 + AGAIN


def test_a_file_of_answers_that_were_paid_for_reads_and_saves_as_it_is() -> None:
    usage = {"input_tokens": 1000, "cache_read_tokens": 900, "cache_write_tokens": 50, "output_tokens": 30}
    ranked = {"ranking": ["there", "you", "T"], "error": "", "requests": 1, "usage": usage}
    unranked = {"ranking": None, "error": "ModelRequestRejectedError: “T”", "requests": 3, "usage": usage}
    record = {
        "doc_id": "web_a",
        "text_sha256": DOCUMENTS["web_a"].sha256,
        "model": "claude",
        "api": "anthropic:claude",
        "asking": ASKING,
        "answers": {
            "6": {"candidates": ["you", "there", "T"], **ranked},
            "12": {"candidates": ["you", "there"], **unranked},
        },
    }
    paid_for = json.dumps(record, ensure_ascii=False) + "\n"
    file = Path("outputs/answers/web_a/claude.json")
    file.parent.mkdir(parents=True)
    file.write_text(paid_for)
    answers = cache.cached(CLAUDE, DOCUMENTS, [SECOND, FIRST])
    assert answers == {
        FIRST: Answer(["there", "you", "T"], None, 1, Usage(1000, 900, 50, 30)),
        SECOND: Answer(None, "ModelRequestRejectedError: “T”", 3, Usage(1000, 900, 50, 30)),
    }
    cache.save(CLAUDE, DOCUMENTS["web_a"], answers)
    assert file.read_text() == paid_for


@pytest.mark.parametrize("key", ["text_sha256", "api", "asking"])
def test_answers_about_another_text_or_asked_another_way_arent_current(key: str) -> None:
    cache.save(CLAUDE, DOCUMENTS["web_a"], {FIRST: Answer(WORDS, None, 1, Usage(1000, 0, 0, 30))})
    assert list(cache.cached(CLAUDE, DOCUMENTS, [FIRST])) == [FIRST]
    file = cache.path("web_a", "claude")
    file.write_text(json.dumps(json.loads(file.read_text()) | {key: "another"}))
    assert cache.cached(CLAUDE, DOCUMENTS, [FIRST]) == {}


def test_a_run_asks_only_the_questions_that_are_new_or_changed(monkeypatch: pytest.MonkeyPatch) -> None:
    labs_answer(monkeypatch, lambda _api, request: sorted(candidates(request)))
    assert asyncio.run(Run([CLAUDE], DOCUMENTS, [FIRST, OTHER], PLENTY).ask()) == []
    answer = cache.cached(CLAUDE, DOCUMENTS, [FIRST])[FIRST]
    assert (answer.ranking, answer.error, answer.requests) == (["T", "there", "you"], None, 1)
    assert answer.usage.input_tokens > 0
    changed = replace(FIRST, candidates=CANDIDATES[1:])  # with other candidates it is a new question
    questions = [changed, SECOND, OTHER]
    assert cache.missing(CLAUDE, DOCUMENTS, questions) == [changed, SECOND]
    assert asyncio.run(Run([CLAUDE], DOCUMENTS, questions, PLENTY).ask()) == []
    assert cache.missing(CLAUDE, DOCUMENTS, questions) == []
    assert cache.summary(CLAUDE, DOCUMENTS, questions) == "claude: 3 of 3 questions answered"


def test_a_run_asks_in_the_texts_order_with_marks_only_where_a_lab_caches_at_them(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    marks: dict[str, list[int]] = {CLAUDE.api: [], GEMINI.api: []}

    def rank(api: str, request: ModelRequest) -> list[str]:
        marks[api].append(sum(isinstance(piece, CachePoint) for piece in content(request)))
        return candidates(request)

    labs_answer(monkeypatch, rank)
    asyncio.run(Run([CLAUDE, GEMINI], DOCUMENTS, [SECOND, FIRST], PLENTY).ask())
    assert marks == {CLAUDE.api: [1, 2], GEMINI.api: [0, 0]}


def test_a_question_a_lab_rejects_has_no_ranking_and_is_asked_again_only_on_request(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def flag(_api: str, _request: ModelRequest) -> list[str]:
        raise ModelRequestRejectedError("claude", "the prompt was flagged")

    labs_answer(monkeypatch, flag)
    run = Run([CLAUDE], DOCUMENTS, [FIRST, SECOND], PLENTY)
    assert asyncio.run(run.ask()) == []  # no ranking is an answer: the run goes on to the next question
    for answer in cache.cached(CLAUDE, DOCUMENTS, [FIRST, SECOND]).values():
        assert answer.ranking is None
        assert answer.error is not None
        assert answer.error.startswith("ModelRequestRejectedError")
    assert run.missing(CLAUDE) == []
    assert cache.summary(CLAUDE, DOCUMENTS, [FIRST, SECOND]) == (
        "claude: 2 of 2 questions answered; 2 without a ranking (2 ModelRequestRejectedError)"
    )
    labs_answer(monkeypatch, lambda _api, _request: WORDS)  # three words, where the second question has two
    again = replace(run, again=True)
    assert again.missing(CLAUDE) == [FIRST, SECOND]
    assert asyncio.run(again.ask()) == []
    assert again.missing(CLAUDE) == [SECOND]
    assert run.missing(CLAUDE) == []


def test_a_failure_that_isnt_a_models_answer_stops_that_model_and_saves_nothing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    requests = []

    def rank(api: str, request: ModelRequest) -> list[str]:
        requests.append(api)
        if api == CLAUDE.api:
            raise ModelAuthenticationError("claude", "the key was refused")
        return candidates(request)

    labs_answer(monkeypatch, rank)
    run = Run([CLAUDE, GEMINI], DOCUMENTS, [FIRST, OTHER], PLENTY, concurrency=1)
    (reason,) = asyncio.run(run.ask())
    assert reason.startswith("claude: ModelAuthenticationError: ")
    assert requests.count(CLAUDE.api) == 1  # it isn't asked about another document
    assert run.missing(CLAUDE) == [FIRST, OTHER]
    assert not cache.path("web_a", "claude").exists()
    assert run.missing(GEMINI) == []


def test_a_run_asks_nothing_more_once_its_cap_is_spent(monkeypatch: pytest.MonkeyPatch) -> None:
    labs_answer(monkeypatch, lambda _api, request: candidates(request))
    run = Run([CLAUDE], DOCUMENTS, [FIRST, SECOND, OTHER], cap=1e-9, concurrency=1)  # one answer spends it
    assert asyncio.run(run.ask()) == ["the cap of $1e-09 is spent, with 2 questions left to ask"]
    (answer,) = cache.cached(CLAUDE, DOCUMENTS, run.questions).values()
    assert run.spent == pytest.approx(CLAUDE.usd(answer.usage))
    assert asyncio.run(replace(run, cap=PLENTY).ask()) == []  # the next run asks the rest
    assert run.missing(CLAUDE) == []
    last = Run([GEMINI], DOCUMENTS, [FIRST], cap=1e-9)
    assert asyncio.run(last.ask()) == []  # it spent its cap on the last question: nothing was stopped
    assert last.spent > last.cap


def test_a_plan_guesses_a_runs_cost_from_the_text_it_shows() -> None:
    run = Run([CLAUDE], DOCUMENTS, [Question("web_a", 3_000_000, CANDIDATES)], PLENTY)
    # a million tokens read, at $4, and a thousand written, at $20 a million
    assert run.plan() == "claude: 1 questions to ask, roughly $4.02"
    assert run.control().plan() == "claude.no-document: 1 questions to ask, roughly $0.02"


def test_the_control_asks_every_fifth_question_of_each_document_in_the_texts_order() -> None:
    first = [Question("web_a", cut, CANDIDATES) for cut in (60, 10, 30, 20, 50, 40)]
    second = [Question("web_b", cut, CANDIDATES) for cut in (5, 6)]
    assert [(question.doc_id, question.cut) for question in control_questions([*first, *second])] == [
        ("web_a", 10),
        ("web_a", 60),
        ("web_b", 5),
    ]


def test_the_control_is_asked_without_the_text_and_its_answers_are_kept_apart(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    read: list[tuple[str | None, object]] = []

    def rank(_api: str, request: ModelRequest) -> list[str]:
        read.append((request.instructions, content(request)))
        return candidates(request)

    labs_answer(monkeypatch, rank)
    assert asyncio.run(Run([CLAUDE], DOCUMENTS, [FIRST, SECOND], PLENTY).control().ask()) == []
    listed = "<candidate>you</candidate>\n<candidate>there</candidate>\n<candidate>T</candidate>"
    # the first question alone: its candidates, and that the text isn't shown
    assert read == [(engine.NO_DOCUMENT, [f"<candidates>\n{listed}\n</candidates>"])]
    assert Path("outputs/answers/web_a/claude.no-document.json").exists()
    assert list(cache.cached(control(CLAUDE), DOCUMENTS, [FIRST])) == [FIRST]
    assert cache.cached(CLAUDE, DOCUMENTS, [FIRST]) == {}  # the model itself has answered nothing
