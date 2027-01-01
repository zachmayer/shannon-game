import asyncio
import json
import re
from dataclasses import replace
from datetime import date
from pathlib import Path

import pytest
from pydantic_ai.exceptions import ContentFilterError, ModelRequestRejectedError
from pydantic_ai.messages import ModelMessage, ModelRequest, ModelResponse, TextPart, UserPromptPart
from pydantic_ai.models.function import AgentInfo, FunctionModel
from stand_ins import candidates, labs_answer, post

from shannon_game.answers import AGAIN, ASKING, Answer, cache, control, control_questions, engine
from shannon_game.answers.run import ROUGH_OUTPUT, Run
from shannon_game.closed import ClosedModel, Usage
from shannon_game.phrases import PASSAGE
from shannon_game.questions import Question

DOCUMENTS = {doc_id: post(doc_id, "# T\nhi there you") for doc_id in ("web_a", "web_b")}
TEXT = DOCUMENTS["web_a"].text
OFFICIAL = ("there", "you", "T")
FIRST, SECOND = Question("web_a", 6, OFFICIAL), Question("web_a", 12, OFFICIAL[:2])
OTHER = Question("web_b", 6, OFFICIAL)  # another document's
CLAUDE = ClosedModel("claude", "anthropic:claude", date(2026, 9, 1), 4.0, 0.2, 5.0, 20.0)
GEMINI = ClosedModel("gemini", "google:gemini", date(2026, 8, 1), 1.0, 0.1, 1.0, 5.0)
PLENTY = 1000.0  # a cap no test's run spends


@pytest.fixture(autouse=True)
def _an_empty_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)


def test_a_prompt_is_the_task_the_passage_and_the_candidates() -> None:
    listed = "\n".join(f"<continuation>{candidate}</continuation>" for candidate in FIRST.shown)
    assert engine.prompt(FIRST, TEXT) == (
        "The passage below is an excerpt from a longer text: it starts at a random point and stops partway "
        "through. One of the ten continuations is the real one.\n\n"
        "Rank the continuations from the most likely authentic continuation down. Write out each one exactly "
        "as given.\n\n"
        "Do NOT think before you answer, not even briefly: no reasoning, no internal scratchpad, no "
        "checking. This measures your first instinct, so an answer that follows any thinking is thrown out, "
        "even a correct one. This is not a trick question. Start writing the ranking immediately.\n\n"
        "<passage>\nT\nhi\n</passage>\n\n"
        f"<continuations>\n{listed}\n</continuations>\n\n"
        "No thinking. Write the ranking now."
    )


def test_the_controls_prompt_is_the_same_without_the_passage() -> None:
    unseen = re.sub("<passage>.*</passage>\n\n", "", engine.prompt(FIRST, TEXT), flags=re.DOTALL)
    unseen = unseen.replace("The passage below is", "A passage, which isn't shown, is")
    assert engine.prompt(FIRST, None) == unseen


def test_a_passage_is_the_last_900_characters_from_the_first_word_that_starts_in_them() -> None:
    assert engine.passage("a " * 1000, 1000) == ("a " * 450)
    long = "x" * (PASSAGE - 5)
    assert engine.passage(f"one two {long} hi there", len(f"one two {long} hi")) == f"{long} hi"
    assert engine.passage(f"one two\n{long}  hi", len(f"one two\n{long}")) == f"two\n{long}"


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


def ask(model: FunctionModel, shown: list[str]) -> Answer:
    return asyncio.run(engine.ask(engine.make_agent(model), "x", shown))


def test_an_answer_that_isnt_each_candidate_once_is_sent_back_with_what_is_wrong() -> None:
    sent_back: list[str] = []
    rankings = (["you", "you", "T"], ["there", "you", "T"])
    answer = ask(replies(*rankings, sent_back=sent_back), ["you", "there", "T"])
    assert (answer.ranking, answer.error, answer.requests) == (["there", "you", "T"], None, 2)
    (told,) = sent_back
    assert "The ranking must list each of the 3 continuations once." in told


def test_every_message_is_saved_with_what_the_lab_said_of_it() -> None:
    answer = ask(replies(["you", "you", "T"], ["there", "you", "T"]), list(OFFICIAL))
    asked, first, sent_back, second = answer.messages
    assert asked["parts"][0]["content"] == "x"
    assert first["parts"][0]["content"] == '{"ranking": ["you", "you", "T"]}'
    assert "each of the 3 continuations once" in str(sent_back["parts"][0]["content"])
    assert second["parts"][0]["content"] == '{"ranking": ["there", "you", "T"]}'
    assert all({"model_name", "timestamp", "duration", "usage"} <= set(reply) for reply in (first, second))


def test_a_model_that_never_gives_each_candidate_once_has_no_ranking() -> None:
    answer = ask(replies(["There", "you", "T"]), list(OFFICIAL))  # a change of case is another candidate
    assert answer.ranking is None
    assert answer.error is not None
    assert answer.error.startswith("UnexpectedModelBehavior")
    assert answer.requests == 1 + AGAIN


def test_a_file_of_answers_that_were_paid_for_reads_and_saves_as_it_is() -> None:
    usage = {
        "input_tokens": 1000,
        "cache_read_tokens": 900,
        "cache_write_tokens": 50,
        "output_tokens": 30,
        "reasoning_tokens": 10,
    }
    said = {"usage": usage, "messages": [{"model_name": "claude", "parts": []}]}
    ranked = {"ranking": ["there", "you", "T"], "error": "", "requests": 1, **said}
    unranked = {"ranking": None, "error": "ContentFilterError: “T”", "requests": 3, **said}
    record = {
        "doc_id": "web_a",
        "text_sha256": DOCUMENTS["web_a"].sha256,
        "model": "claude",
        "api": "anthropic:claude",
        "asking": ASKING,
        "answers": {
            "6": {"candidates": FIRST.shown, **ranked},
            "12": {"candidates": SECOND.shown, **unranked},
        },
    }
    paid_for = json.dumps(record, ensure_ascii=False) + "\n"
    file = Path("outputs/answers/web_a/claude.json")
    file.parent.mkdir(parents=True)
    file.write_text(paid_for)
    answers = cache.cached(CLAUDE, DOCUMENTS, [SECOND, FIRST])
    assert answers == {
        FIRST: Answer(["there", "you", "T"], None, 1, Usage(**usage), said["messages"]),
        SECOND: Answer(None, "ContentFilterError: “T”", 3, Usage(**usage), said["messages"]),
    }
    cache.save(CLAUDE, DOCUMENTS["web_a"], answers)
    assert file.read_text() == paid_for


@pytest.mark.parametrize("key", ["text_sha256", "api", "asking"])
def test_answers_about_another_text_or_asked_another_way_arent_current(key: str) -> None:
    answer = Answer(list(OFFICIAL), None, 1, Usage(1000, 0, 0, 30, 0), [])
    cache.save(CLAUDE, DOCUMENTS["web_a"], {FIRST: answer})
    assert list(cache.cached(CLAUDE, DOCUMENTS, [FIRST])) == [FIRST]
    assert cache.stale(CLAUDE, DOCUMENTS.values()) == []
    file = cache.path("web_a", "claude")
    file.write_text(json.dumps(json.loads(file.read_text()) | {key: "another"}))
    assert cache.cached(CLAUDE, DOCUMENTS, [FIRST]) == {}
    assert cache.stale(CLAUDE, DOCUMENTS.values()) == [file]  # what sg answers stops at


def test_a_run_asks_only_the_questions_that_are_new_or_changed(monkeypatch: pytest.MonkeyPatch) -> None:
    labs_answer(monkeypatch, lambda _api, prompt: sorted(candidates(prompt)))
    assert asyncio.run(Run([CLAUDE], DOCUMENTS, [FIRST, OTHER], PLENTY).ask()) == []
    answer = cache.cached(CLAUDE, DOCUMENTS, [FIRST])[FIRST]
    assert (answer.ranking, answer.error, answer.requests) == (["T", "there", "you"], None, 1)
    assert answer.usage.input_tokens > 0
    changed = replace(FIRST, official=("there", "you", "them"))  # with other candidates it is a new question
    questions = [changed, SECOND, OTHER]
    assert cache.missing(CLAUDE, DOCUMENTS, questions) == [changed, SECOND]
    assert asyncio.run(Run([CLAUDE], DOCUMENTS, questions, PLENTY).ask()) == []
    assert cache.missing(CLAUDE, DOCUMENTS, questions) == []
    assert cache.summary(CLAUDE, DOCUMENTS, questions) == "claude: 3 of 3 questions answered"


def test_a_question_a_model_refuses_has_no_ranking_and_is_asked_again_only_on_request(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def refuse(_api: str, _prompt: str) -> list[str]:
        raise ContentFilterError("refused")

    labs_answer(monkeypatch, refuse)
    run = Run([CLAUDE], DOCUMENTS, [FIRST, SECOND], PLENTY)
    assert asyncio.run(run.ask()) == []  # no ranking is an answer: the run goes on to the next question
    for answer in cache.cached(CLAUDE, DOCUMENTS, [FIRST, SECOND]).values():
        assert answer.ranking is None
        assert answer.error is not None
        assert answer.error.startswith("ContentFilterError")
    assert run.missing(CLAUDE) == []
    assert cache.summary(CLAUDE, DOCUMENTS, [FIRST, SECOND]) == (
        "claude: 2 of 2 questions answered; 2 without a ranking (2 ContentFilterError)"
    )
    labs_answer(monkeypatch, lambda _api, _prompt: list(OFFICIAL))  # three, where the second question has two
    again = replace(run, again=True)
    assert again.missing(CLAUDE) == [FIRST, SECOND]
    assert asyncio.run(again.ask()) == []
    assert again.missing(CLAUDE) == [SECOND]
    assert run.missing(CLAUDE) == []


def test_a_failure_that_isnt_a_models_answer_stops_that_model_and_saves_nothing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    requests = []

    def rank(api: str, prompt: str) -> list[str]:
        requests.append(api)
        if api == CLAUDE.api:
            raise ModelRequestRejectedError("claude", "the schema was refused")
        return candidates(prompt)

    labs_answer(monkeypatch, rank)
    run = Run([CLAUDE, GEMINI], DOCUMENTS, [FIRST, OTHER], PLENTY, concurrency=1)
    (reason,) = asyncio.run(run.ask())
    assert reason.startswith("claude: ModelRequestRejectedError: ")
    assert requests.count(CLAUDE.api) == 1  # it isn't asked about another document
    assert run.missing(CLAUDE) == [FIRST, OTHER]
    assert not cache.path("web_a", "claude").exists()
    assert run.missing(GEMINI) == []


def test_a_run_asks_nothing_more_once_its_cap_is_spent(monkeypatch: pytest.MonkeyPatch) -> None:
    labs_answer(monkeypatch, lambda _api, prompt: candidates(prompt))
    run = Run([CLAUDE], DOCUMENTS, [FIRST, SECOND, OTHER], cap=1e-9, concurrency=1)  # one answer spends it
    assert asyncio.run(run.ask()) == ["the cap of $1e-09 is spent, with 2 questions left to ask"]
    (answer,) = cache.cached(CLAUDE, DOCUMENTS, run.questions).values()
    assert run.spent == pytest.approx(CLAUDE.usd(answer.usage))
    assert asyncio.run(replace(run, cap=PLENTY).ask()) == []  # the next run asks the rest
    assert run.missing(CLAUDE) == []
    last = Run([GEMINI], DOCUMENTS, [FIRST], cap=1e-9)
    assert asyncio.run(last.ask()) == []  # it spent its cap on the last question: nothing was stopped
    assert last.spent > last.cap


def test_a_plan_guesses_a_runs_cost_from_the_prompts() -> None:
    run = Run([CLAUDE], DOCUMENTS, [replace(FIRST, official=("x" * 3_000_000, "you"))], PLENTY)
    usd = 4 + 20 * ROUGH_OUTPUT / 1e6  # about a million tokens read, at $4 a million, and an answer at $20
    assert run.plan() == f"claude: 1 questions to ask, roughly ${usd:.2f}"
    assert run.control().plan() == f"claude.no-passage: 1 questions to ask, roughly ${usd:.2f}"


def test_the_control_asks_every_fifth_question_of_each_document_in_the_texts_order() -> None:
    first = [Question("web_a", cut, OFFICIAL) for cut in (60, 10, 30, 20, 50, 40)]
    second = [Question("web_b", cut, OFFICIAL) for cut in (5, 6)]
    assert [(question.doc_id, question.cut) for question in control_questions([*first, *second])] == [
        ("web_a", 10),
        ("web_a", 60),
        ("web_b", 5),
    ]


def test_the_control_is_asked_without_the_passage_and_its_answers_are_kept_apart(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    read: list[str] = []

    def rank(_api: str, prompt: str) -> list[str]:
        read.append(prompt)
        return candidates(prompt)

    labs_answer(monkeypatch, rank)
    assert asyncio.run(Run([CLAUDE], DOCUMENTS, [FIRST, SECOND], PLENTY).control().ask()) == []
    assert read == [engine.prompt(FIRST, None)]  # the first question alone
    assert Path("outputs/answers/web_a/claude.no-passage.json").exists()
    assert list(cache.cached(control(CLAUDE), DOCUMENTS, [FIRST])) == [FIRST]
    assert cache.cached(CLAUDE, DOCUMENTS, [FIRST]) == {}  # the model itself has answered nothing
