"""What each lab's API is sent, read from Pydantic AI's requests on a transport that answers from memory.
"The least reasoning a model allows" and "JSON held to a schema" are Pydantic AI's mappings, so an upgrade
that moves either fails here."""

import asyncio
import json
from typing import Any

import httpx2
import pytest
from pydantic_ai import models
from pydantic_ai.exceptions import DeprecatedModelWarning
from pydantic_ai.models import Model, create_async_httpx2_client
from pydantic_ai.models.anthropic import AnthropicModel
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.models.openai import OpenAIResponsesModel
from pydantic_ai.providers.anthropic import AnthropicProvider
from pydantic_ai.providers.google import GoogleProvider
from pydantic_ai.providers.openai import OpenAIProvider

from shannon_game import answers, closed
from shannon_game.questions import REAL, SAMPLED, Candidate, Question

RANKED = ["there", "you", "T"]
REPLY = json.dumps({"ranking": RANKED})  # each lab's answer is this text: none is offered a tool
TOLD = json.dumps(REPLY)[1:-1]  # the answer as it sits inside a lab's reply
SHORT = json.dumps(json.dumps({"ranking": RANKED[:-1]}))[1:-1]  # the same answer without its last candidate
WORDS = {"type": "string"}  # what the schema each lab is sent holds the ranking's items to
ANTHROPIC = {
    "id": "msg_1",
    "type": "message",
    "role": "assistant",
    "model": "claude",
    "content": [{"type": "text", "text": REPLY}],
    "stop_reason": "end_turn",
    "stop_sequence": None,
    "usage": {
        "input_tokens": 100,
        "output_tokens": 300,
        "cache_creation_input_tokens": 400,
        "cache_read_input_tokens": 1500,
    },
}
OPENAI = {
    "id": "resp_1",
    "object": "response",
    "created_at": 1796400000,
    "model": "gpt",
    "status": "completed",
    "output": [
        {
            "type": "message",
            "id": "msg_1",
            "role": "assistant",
            "status": "completed",
            "content": [{"type": "output_text", "text": REPLY, "annotations": []}],
        }
    ],
    "parallel_tool_calls": True,
    "tool_choice": "auto",
    "tools": [],
    "usage": {
        "input_tokens": 2000,
        "input_tokens_details": {"cached_tokens": 1500, "cache_write_tokens": 400},
        "output_tokens": 300,
        "output_tokens_details": {"reasoning_tokens": 256},
        "total_tokens": 2300,
    },
}
GOOGLE = {
    "candidates": [
        {
            "content": {"role": "model", "parts": [{"text": REPLY}]},
            "finishReason": "STOP",
            "index": 0,
        }
    ],
    "usageMetadata": {
        "promptTokenCount": 2000,
        "cachedContentTokenCount": 1500,
        "candidatesTokenCount": 44,
        "thoughtsTokenCount": 256,
        "totalTokenCount": 2300,
    },
    "modelVersion": "gemini",
    "responseId": "r",
}
TEXT = "# T\nhi there you"
QUESTION = Question(
    "web_a", 12, [Candidate("you", SAMPLED), Candidate("there", REAL), Candidate("T", SAMPLED)]
)


@pytest.fixture(autouse=True)
def _requests_reach_only_the_stand_in(monkeypatch: pytest.MonkeyPatch) -> None:
    """These tests send real requests, to a transport that answers from memory, at a made-up host."""
    monkeypatch.setattr(models, "ALLOW_MODEL_REQUESTS", True)


class Lab:
    """A stand-in for a lab's API: it keeps each request's body and answers with a fixed reply."""

    def __init__(self, reply: dict[str, Any]) -> None:
        self.reply = reply
        self.bodies: list[dict[str, Any]] = []

    def __call__(self, request: httpx2.Request) -> httpx2.Response:
        self.bodies.append(json.loads(request.content))
        return httpx2.Response(200, json=self.reply)

    def client(self) -> httpx2.AsyncClient:
        return create_async_httpx2_client(transport=httpx2.MockTransport(self))


class ForgetfulLab(Lab):
    """A lab whose first answer leaves a candidate out, so the question is asked again."""

    def __call__(self, request: httpx2.Request) -> httpx2.Response:
        self.bodies.append(json.loads(request.content))
        if len(self.bodies) > 1:
            return httpx2.Response(200, json=self.reply)
        return httpx2.Response(200, json=json.loads(json.dumps(self.reply).replace(TOLD, SHORT)))


def asked_again(model: Model, lab: Lab, api: str) -> tuple[dict[str, Any], dict[str, Any]]:
    """The bodies of the two requests the model's lab received for QUESTION: the question, then the question
    with the lab's first answer and what was wrong with it."""
    content = answers.prompt(TEXT, QUESTION, [3, 6], cache_point=answers.caches_at_marks(api))
    shown = [candidate.word for candidate in QUESTION.candidates]
    ranking, error, usage = asyncio.run(answers.ask(answers.asker(model), content, shown))
    assert (ranking, error, usage.requests) == (RANKED, "", 2)
    first, second = lab.bodies
    return first, second


def asked(model: Model, lab: Lab, api: str) -> tuple[dict[str, Any], Any]:
    """The body of the one request the model's lab received for QUESTION, the third of its document, and
    the usage reported back. api is the model's name in inputs/models.toml: it decides the cache marks."""
    content = answers.prompt(TEXT, QUESTION, [3, 6], cache_point=answers.caches_at_marks(api))
    shown = [candidate.word for candidate in QUESTION.candidates]
    ranking, error, usage = asyncio.run(answers.ask(answers.asker(model), content, shown))
    assert (ranking, error) == (RANKED, "")
    (body,) = lab.bodies
    assert not body.get("tools")
    return body, usage


# Each Claude model's thinking setting and effort: METHOD_DETAILS step 5 has the same table.
CLAUDE_REASONING = [
    ("claude-fable-5-2", {"type": "adaptive"}, "low"),  # can't stop thinking: its least effort
    ("claude-fable-5-1", {"type": "adaptive"}, "low"),
    ("claude-fable-5", {"type": "adaptive"}, "low"),
    ("claude-opus-5-5", {"type": "adaptive"}, "low"),
    ("claude-sonnet-5-5", {"type": "between_tools"}, None),  # no thinking before an answer
    ("claude-haiku-5-5", {"type": "disabled"}, None),
    ("claude-opus-5", {"type": "disabled"}, None),
    ("claude-sonnet-5", {"type": "disabled"}, None),
    ("claude-opus-4-8", None, None),  # the 4.x models think only when asked to
    ("claude-opus-4-7", None, None),
    ("claude-opus-4-6", None, None),
    ("claude-sonnet-4-6", None, None),
    ("claude-haiku-4-5", None, None),
]


@pytest.mark.parametrize(("name", "thinking", "effort"), CLAUDE_REASONING)
def test_claude_reasons_as_little_as_it_allows_and_caches_the_text(
    name: str, thinking: dict[str, str] | None, effort: str | None
) -> None:
    lab = Lab(ANTHROPIC)
    provider = AnthropicProvider(
        api_key="none", base_url="http://anthropic.invalid", http_client=lab.client()
    )
    body, usage = asked(AnthropicModel(name, provider=provider), lab, f"anthropic:{name}")
    assert body.get("thinking") == thinking
    assert body["output_config"].get("effort") == effort
    answer = body["output_config"]["format"]
    assert (answer["type"], answer["schema"]["properties"]["ranking"]["items"]) == ("json_schema", WORDS)
    assert body["max_tokens"] == answers.MAX_TOKENS
    first, second, third, ask = body["messages"][0]["content"]
    assert (first["text"], second["text"], third["text"]) == ("<document>\n# T", "\nhi", " there")
    # marks on the text's last two pieces: where the question before stopped, and where this one does
    assert "cache_control" not in first
    assert second["cache_control"]["type"] == third["cache_control"]["type"] == "ephemeral"
    assert ask["text"].startswith("\n</document>\n<candidates>")
    assert "cache_control" not in ask
    # every token read, the cache's included
    assert (usage.input_tokens, usage.cache_read_tokens, usage.cache_write_tokens) == (2000, 1500, 400)


RETIRING = ("gpt-5", "o3")  # OpenAI retires both on 2026-12-11: Pydantic AI warns on each request to one


def gpt(name: str) -> tuple[dict[str, Any], Any]:
    lab = Lab(OPENAI)
    provider = OpenAIProvider(api_key="none", base_url="http://openai.invalid/v1", http_client=lab.client())
    model = OpenAIResponsesModel(name, provider=provider)
    if name not in RETIRING:
        return asked(model, lab, f"openai:{name}")
    with pytest.warns(DeprecatedModelWarning, match="retirement date of 2026-12-11"):
        return asked(model, lab, f"openai:{name}")


# Each GPT model's reasoning effort.
GPT_REASONING = [
    ("gpt-6.2-astra", "low"),
    ("gpt-6.2-sol", "low"),
    ("gpt-6-astra", "low"),
    ("gpt-6.1-sol", "low"),
    ("gpt-6.1-terra", "none"),
    ("gpt-6-sol", "none"),
    ("gpt-6-luna", "none"),
    ("gpt-5.6-sol", "none"),
    ("gpt-5.6-terra", "none"),
    ("gpt-5.6-luna", "none"),
    ("gpt-5.5", "none"),
    ("gpt-5.4", "none"),
    ("gpt-5.4-mini", "none"),
    ("gpt-5.2", "none"),
    ("gpt-5", "minimal"),
    ("o3", "low"),  # can't stop reasoning
]


@pytest.mark.parametrize(("name", "effort"), GPT_REASONING)
def test_gpt_reasons_as_little_as_it_allows(name: str, effort: str) -> None:
    body, usage = gpt(name)
    assert body["reasoning"]["effort"] == effort
    answer = body["text"]["format"]
    assert (answer["type"], answer["strict"]) == ("json_schema", True)
    assert answer["schema"]["properties"]["ranking"]["items"] == WORDS
    assert body["max_output_tokens"] == answers.MAX_TOKENS
    # every token read, the cache's included: those read from it and those written to it
    read = (usage.input_tokens, usage.cache_read_tokens, usage.cache_write_tokens)
    assert (*read, usage.output_tokens) == (2000, 1500, 400, 300)


@pytest.mark.parametrize(
    "name",
    [
        "gpt-6.2-astra",
        "gpt-6.2-sol",
        "gpt-6.1-terra",
        "gpt-6.1-sol",
        "gpt-6-sol",
        "gpt-6-luna",
        "gpt-6-astra",
        "gpt-5.6-sol",
        "gpt-5.6-terra",
        "gpt-5.6-luna",
    ],
)
def test_gpt_from_5_6_is_sent_the_text_marked_for_its_cache(name: str) -> None:
    body, _ = gpt(name)
    # The text is the last message: Pydantic AI sends GPT-6.2 the instructions as a message ahead of it,
    # and the earlier models in a field of their own.
    first, second, third, ask = body["input"][-1]["content"]
    assert (first["text"], second["text"], third["text"]) == ("<document>\n# T", "\nhi", " there")
    assert "prompt_cache_breakpoint" not in first  # as for Claude: marks on the text's last two pieces
    assert second["prompt_cache_breakpoint"] == third["prompt_cache_breakpoint"] == {"mode": "explicit"}
    assert ask["text"].startswith("\n</document>\n<candidates>")
    assert "prompt_cache_breakpoint" not in ask


@pytest.mark.parametrize("name", ["gpt-5.5", "gpt-5.4", "gpt-5.4-mini", "gpt-5.2", "gpt-5", "o3"])
def test_earlier_gpt_is_sent_one_text_and_caches_its_start_unasked(name: str) -> None:
    body, _ = gpt(name)
    (part,) = body["input"][0]["content"]
    assert part["text"].startswith("<document>\n# T\nhi there\n</document>")
    assert "prompt_cache_breakpoint" not in part


# Each Gemini model's thinking level.
GEMINI_REASONING = [
    ("gemini-4-neon", "LOW"),  # Gemini 4 can't stop thinking, and takes no level below low
    ("gemini-4-hydrogen", "LOW"),
    ("gemini-4-carbon", "LOW"),
    ("gemini-3.1-pro-preview", "LOW"),
    ("gemini-3.8-flash", "LOW"),
    ("gemini-3.6-flash", "MINIMAL"),
    ("gemini-3.5-flash-lite", "MINIMAL"),
    ("gemini-3.1-flash-lite", "MINIMAL"),
    ("gemini-3-flash-preview", "MINIMAL"),
]


@pytest.mark.parametrize(("name", "level"), GEMINI_REASONING)
def test_gemini_reasons_as_little_as_it_allows(name: str, level: str) -> None:
    lab = Lab(GOOGLE)
    provider = GoogleProvider(api_key="none", base_url="http://google.invalid", http_client=lab.client())
    body, usage = asked(GoogleModel(name, provider=provider), lab, f"google:{name}")
    assert body["generationConfig"]["thinkingConfig"]["thinking_level"] == level
    assert body["generationConfig"]["responseMimeType"] == "application/json"
    assert body["generationConfig"]["responseJsonSchema"]["properties"]["ranking"]["items"] == WORDS
    assert body["generationConfig"]["maxOutputTokens"] == answers.MAX_TOKENS
    (part,) = body["contents"][0]["parts"]
    assert part["text"].startswith("<document>\n# T\nhi there\n</document>")
    assert (usage.input_tokens, usage.cache_read_tokens, usage.output_tokens) == (
        2000,
        1500,
        300,
    )  # thoughts count


@pytest.mark.parametrize("name", ["claude-haiku-5-5", "claude-sonnet-4-6", "claude-opus-5-5"])
def test_claude_asked_again_is_sent_what_it_was_sent_and_then_what_was_wrong(name: str) -> None:
    lab = ForgetfulLab(ANTHROPIC)
    provider = AnthropicProvider(
        api_key="none", base_url="http://anthropic.invalid", http_client=lab.client()
    )
    first, second = asked_again(AnthropicModel(name, provider=provider), lab, f"anthropic:{name}")
    # Pydantic AI adds no paragraph of its own to what Claude is told: the second request starts as the
    # first did, so it reads the first one's text from the cache
    assert first["system"] == [{"type": "text", "text": answers.INSTRUCTIONS}]
    assert {**second, "messages": []} == {**first, "messages": []}
    assert second["messages"][0] == first["messages"][0]
    assert [message["role"] for message in second["messages"]] == ["user", "assistant", "user"]
    assert 'Missing: ["T"]' in second["messages"][2]["content"][0]["text"]


def test_gpt_asked_again_is_sent_what_it_was_sent_and_then_what_was_wrong() -> None:
    lab = ForgetfulLab(OPENAI)
    provider = OpenAIProvider(api_key="none", base_url="http://openai.invalid/v1", http_client=lab.client())
    model = OpenAIResponsesModel("gpt-6-luna", provider=provider)
    first, second = asked_again(model, lab, "openai:gpt-6-luna")
    assert second["instructions"] == first["instructions"] == answers.INSTRUCTIONS
    assert second["input"][0] == first["input"][0]
    assert [turn["role"] for turn in second["input"]] == ["user", "assistant", "user"]
    assert 'Missing: ["T"]' in second["input"][2]["content"]


def test_gemini_asked_again_is_sent_what_it_was_sent_and_then_what_was_wrong() -> None:
    lab = ForgetfulLab(GOOGLE)
    provider = GoogleProvider(api_key="none", base_url="http://google.invalid", http_client=lab.client())
    model = GoogleModel("gemini-3.8-flash", provider=provider)
    first, second = asked_again(model, lab, "google:gemini-3.8-flash")
    assert second["systemInstruction"] == first["systemInstruction"]
    assert [part["text"] for part in first["systemInstruction"]["parts"]] == [answers.INSTRUCTIONS]
    assert second["contents"][0] == first["contents"][0]
    assert [turn["role"] for turn in second["contents"]] == ["user", "model", "user"]
    assert 'Missing: ["T"]' in second["contents"][2]["parts"][0]["text"]


def test_every_closed_model_is_checked_for_the_reasoning_it_is_sent() -> None:
    checked = [name for name, *_ in (*CLAUDE_REASONING, *GPT_REASONING, *GEMINI_REASONING)]
    assert sorted(checked) == sorted(model.name for model in closed.parse(closed.MODELS.read_text()))
