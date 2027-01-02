"""What each lab's API is sent, and the usage read from its reply: Pydantic AI's requests, on a transport that
answers from memory. "The least reasoning a model allows", "JSON held to a schema" and the tokens a model
thought for are Pydantic AI's mappings, so an upgrade that moves one fails here."""

import asyncio
import json
from typing import Any

import httpx2
import pytest
from pydantic_ai import models
from pydantic_ai.models import Model, create_async_httpx2_client
from pydantic_ai.models.anthropic import AnthropicModel
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.models.openai import OpenAIResponsesModel
from pydantic_ai.providers.anthropic import AnthropicProvider
from pydantic_ai.providers.google import GoogleProvider
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.providers.openrouter import OpenRouterProvider

from shannon_game import closed
from shannon_game.answers import MAX_TOKENS, Answer, engine
from shannon_game.closed import Usage
from shannon_game.questions import Question

RANKED = ["there", "you", "T"]
REPLY = json.dumps({"ranking": RANKED})  # each lab's answer is this text: none is offered a tool
TOLD = json.dumps(REPLY)[1:-1]  # the answer as it sits inside a lab's reply
SHORT = json.dumps(json.dumps({"ranking": RANKED[:-1]}))[1:-1]  # the same answer without its last candidate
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
        "output_tokens_details": {"thinking_tokens": 256},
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
QUESTION = Question("web_a", 12, ("there", "you", "T"))
PROMPT = engine.prompt(QUESTION, TEXT)
# Pydantic AI and Anthropic's SDK warn on a request to a model being retired: inputs/models.toml has the dates
pytestmark = pytest.mark.filterwarnings("ignore:(The m|M)odel '.+' is deprecated")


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


def ask(model: Model) -> Answer:
    answer = asyncio.run(engine.ask(engine.make_agent(model), PROMPT, QUESTION.shown))
    assert (answer.ranking, answer.error) == (RANKED, None)
    return answer


def one_request(model: Model, lab: Lab) -> tuple[dict[str, Any], Usage]:
    """The body of the one request the model's lab received for QUESTION, and the usage reported back."""
    answer = ask(model)
    (body,) = lab.bodies
    assert not body.get("tools")
    return body, answer.usage


def two_requests(model: Model, lab: ForgetfulLab) -> tuple[dict[str, Any], dict[str, Any]]:
    """The bodies of the two requests the model's lab received for QUESTION: the question, then the question
    with the lab's first answer and what was wrong with it."""
    assert ask(model).requests == 2  # noqa: PLR2004 -- two
    first, second = lab.bodies
    return first, second


# Each Claude model's thinking setting and effort: METHOD_DETAILS step 4 has the same table.
CLAUDE_REASONING = [
    ("claude-fable-5-2", {"type": "adaptive"}, "low"),  # can't stop thinking: its least effort
    ("claude-fable-5-1", {"type": "adaptive"}, "low"),
    ("claude-fable-5", {"type": "adaptive"}, "low"),
    ("claude-opus-5-6", {"type": "adaptive"}, "low"),
    ("claude-opus-5-5", {"type": "adaptive"}, "low"),
    ("claude-sonnet-5-6", {"type": "adaptive"}, "low"),
    ("claude-sonnet-5-5", {"type": "between_tools"}, None),  # no thinking before an answer
    ("claude-haiku-5-5", {"type": "disabled"}, None),
    ("claude-opus-5", {"type": "disabled"}, None),
    ("claude-sonnet-5", {"type": "disabled"}, None),
    ("claude-opus-4-8", None, None),  # the 4.x models think only when asked to
    ("claude-opus-4-7", None, None),
    ("claude-opus-4-6", None, None),
    ("claude-opus-4-5", None, None),
    ("claude-sonnet-4-6", None, None),
    ("claude-haiku-4-5", None, None),
]


@pytest.mark.parametrize(("name", "thinking", "effort"), CLAUDE_REASONING)
def test_claude_reasons_as_little_as_it_allows(
    name: str, thinking: dict[str, str] | None, effort: str | None
) -> None:
    lab = Lab(ANTHROPIC)
    provider = AnthropicProvider(
        api_key="none", base_url="http://anthropic.invalid", http_client=lab.client()
    )
    body, usage = one_request(engine.claude_model(name, provider), lab)
    assert body.get("thinking") == thinking
    assert body["output_config"].get("effort") == effort
    answer = body["output_config"]["format"]
    items = answer["schema"]["properties"]["ranking"]["items"]
    assert (answer["type"], items["enum"]) == ("json_schema", QUESTION.shown)
    assert body["max_tokens"] == MAX_TOKENS
    assert "store" not in body
    (part,) = body["messages"][0]["content"]
    assert part["text"] == PROMPT
    # every token read, the cache's included
    assert usage == Usage(2000, 1500, 400, 300, 256)


# Each GPT model's reasoning effort.
GPT_REASONING = [
    ("chat-latest", None),  # ChatGPT's Instant model, which doesn't reason
    ("gpt-6.3-astra", "low"),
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
    ("gpt-5.4-nano", "none"),
    ("gpt-5.3-codex", "none"),
    ("gpt-5.2", "none"),
    ("gpt-5.1", "none"),
    ("gpt-4.1", None),  # doesn't reason
    ("gpt-4.1-mini", None),
    ("gpt-4o", None),
    ("gpt-4o-2024-11-20", None),
    ("gpt-4o-mini", None),
]


@pytest.mark.parametrize(("name", "effort"), GPT_REASONING)
def test_gpt_reasons_as_little_as_it_allows(name: str, effort: str | None) -> None:
    lab = Lab(OPENAI)
    provider = OpenAIProvider(api_key="none", base_url="http://openai.invalid/v1", http_client=lab.client())
    body, usage = one_request(engine.openai_model(name, provider), lab)
    assert body.get("reasoning", {}).get("effort") == effort
    answer = body["text"]["format"]
    assert (answer["type"], answer["strict"]) == ("json_schema", True)
    assert answer["schema"]["properties"]["ranking"]["items"]["enum"] == QUESTION.shown
    assert body["max_output_tokens"] == MAX_TOKENS
    assert body["store"] is False  # OpenAI keeps no copy
    (message,) = body["input"]
    assert message["content"] == PROMPT
    # every token read, the cache's included: those read from it and those written to it
    assert usage == Usage(2000, 1500, 400, 300, 256)


@pytest.mark.parametrize("name", [name for name in engine.REASONS_LIKE if name.startswith("gpt")])
def test_pydantic_ai_still_needs_told_how_a_newer_gpt_reasons(name: str) -> None:
    """Pydantic AI sends a model it doesn't know no reasoning effort. Once it sends one, the model's entry in
    REASONS_LIKE can go."""
    lab = Lab(OPENAI)
    provider = OpenAIProvider(api_key="none", base_url="http://openai.invalid/v1", http_client=lab.client())
    body, _ = one_request(OpenAIResponsesModel(name, provider=provider), lab)
    assert "reasoning" not in body


@pytest.mark.parametrize("name", [name for name in engine.REASONS_LIKE if name.startswith("claude")])
def test_pydantic_ai_still_needs_told_how_a_newer_claude_reasons(name: str) -> None:
    """Pydantic AI turns off the thinking of a Claude 5 model it doesn't know, which Anthropic rejects for one
    that can't stop. Once it doesn't, the model's entry in REASONS_LIKE can go."""
    lab = Lab(ANTHROPIC)
    provider = AnthropicProvider(
        api_key="none", base_url="http://anthropic.invalid", http_client=lab.client()
    )
    body, _ = one_request(AnthropicModel(name, provider=provider), lab)
    assert body["thinking"] == {"type": "disabled"}


# Each Gemini model's thinking level.
GEMINI_REASONING = [
    ("gemini-4-neon", "LOW"),  # Gemini 4 can't stop thinking, and takes no level below low
    ("gemini-4-hydrogen", "LOW"),
    ("gemini-helium", "MINIMAL"),
    ("gemini-4-carbon", "LOW"),
    ("gemini-3.1-pro-preview", "LOW"),
    ("gemini-3.1-pro-preview-customtools", "LOW"),
    ("gemini-3.8-flash", "LOW"),
    ("gemini-3.6-flash", "MINIMAL"),
    ("gemini-3.5-flash-lite", "MINIMAL"),
    ("gemini-3.1-flash-lite", "MINIMAL"),
    ("gemini-3-flash-preview", "MINIMAL"),
    ("gemini-robotics-er-2-preview", "MINIMAL"),
]


@pytest.mark.parametrize(("name", "level"), GEMINI_REASONING)
def test_gemini_reasons_as_little_as_it_allows(name: str, level: str) -> None:
    lab = Lab(GOOGLE)
    provider = GoogleProvider(api_key="none", base_url="http://google.invalid", http_client=lab.client())
    body, usage = one_request(GoogleModel(name, provider=provider), lab)
    assert body["generationConfig"]["thinkingConfig"]["thinking_level"] == level
    assert body["generationConfig"]["responseMimeType"] == "application/json"
    schema = body["generationConfig"]["responseJsonSchema"]
    assert schema["properties"]["ranking"]["items"]["enum"] == QUESTION.shown
    assert body["generationConfig"]["maxOutputTokens"] == MAX_TOKENS
    assert "store" not in body
    (part,) = body["contents"][0]["parts"]
    assert part["text"] == PROMPT
    assert usage == Usage(2000, 1500, 0, 300, 256)  # thoughts count as written


@pytest.mark.parametrize("name", ["claude-haiku-5-5", "claude-sonnet-4-6", "claude-opus-5-5"])
def test_claude_asked_again_is_sent_what_it_was_sent_and_then_what_was_wrong(name: str) -> None:
    lab = ForgetfulLab(ANTHROPIC)
    provider = AnthropicProvider(
        api_key="none", base_url="http://anthropic.invalid", http_client=lab.client()
    )
    first, second = two_requests(AnthropicModel(name, provider=provider), lab)
    assert "system" not in {**first, **second}  # Pydantic AI adds no paragraph of its own
    assert second["messages"][0] == first["messages"][0]
    assert [message["role"] for message in second["messages"]] == ["user", "assistant", "user"]
    assert "each of the 3 continuations once" in second["messages"][2]["content"][0]["text"]


def test_gpt_asked_again_is_sent_what_it_was_sent_and_then_what_was_wrong() -> None:
    lab = ForgetfulLab(OPENAI)
    provider = OpenAIProvider(api_key="none", base_url="http://openai.invalid/v1", http_client=lab.client())
    first, second = two_requests(OpenAIResponsesModel("gpt-6-luna", provider=provider), lab)
    assert "instructions" not in {**first, **second}
    assert second["input"][0] == first["input"][0]
    assert [turn["role"] for turn in second["input"]] == ["user", "assistant", "user"]
    assert "each of the 3 continuations once" in second["input"][2]["content"]


def test_gemini_asked_again_is_sent_what_it_was_sent_and_then_what_was_wrong() -> None:
    lab = ForgetfulLab(GOOGLE)
    provider = GoogleProvider(api_key="none", base_url="http://google.invalid", http_client=lab.client())
    first, second = two_requests(GoogleModel("gemini-3.8-flash", provider=provider), lab)
    assert "systemInstruction" not in {**first, **second}
    assert second["contents"][0] == first["contents"][0]
    assert [turn["role"] for turn in second["contents"]] == ["user", "model", "user"]
    assert "each of the 3 continuations once" in second["contents"][2]["parts"][0]["text"]


CHAT = {
    "id": "gen-1",
    "object": "chat.completion",
    "created": 1796400000,
    "model": "open",
    "provider": "Host",
    "choices": [
        {
            "index": 0,
            "finish_reason": "stop",
            "native_finish_reason": "stop",
            "message": {"role": "assistant", "content": REPLY},
        }
    ],
    "usage": {
        "prompt_tokens": 2000,
        "prompt_tokens_details": {"cached_tokens": 1500, "cache_write_tokens": 400},
        "completion_tokens": 300,
        "completion_tokens_details": {"reasoning_tokens": 256},
        "total_tokens": 2300,
    },
}
# Each of OpenRouter's models' reasoning effort.
OPENROUTER_REASONING = [
    ("claude-opus-4-1", "none"),
    ("kimi-k3.1-pro", "none"),
    ("deepseek-v4.1-flash-1017", "none"),
    ("deepseek-v4.1-flash", "none"),
    ("deepseek-v4-pro-0813", "none"),
    ("nemotron-3.5-super-vl", "none"),
    ("nemotron-3-ultra", "none"),
    ("mimo-v2.6-pro", "none"),
    ("mimo-v2.6-flash", "none"),
    ("hy4-flash", "none"),
    ("qwen4-max", "none"),
    ("inkling-2-mini", "none"),
    ("grok-4.7", "low"),
    ("muse-wonder", "minimal"),
    ("muse-glimmer-1.5", "minimal"),
    ("mistral-large-4", "low"),
    ("mistral-5-flash", "low"),
    ("mistral-5-nano", "low"),
    ("inkling-2-small", "minimal"),
    ("hy4", "none"),
    ("ergo-1.0", "low"),
    ("glm-5.3-flash", "minimal"),  # can't stop reasoning
    ("muse-spark-1.3", "minimal"),
]


@pytest.mark.parametrize(("name", "effort"), OPENROUTER_REASONING)
def test_openrouters_models_reason_as_little_as_they_allow_on_one_host(name: str, effort: str) -> None:
    (api,) = [model.api for model in closed.read() if model.name == name]
    reply = json.loads(json.dumps(CHAT))
    by_tool = name == "claude-opus-4-1"  # its host can't hold an answer to a schema
    if by_tool:
        call = {
            "id": "call_1",
            "type": "function",
            "function": {"name": "final_result", "arguments": REPLY},
        }
        reply["choices"][0]["message"] = {"role": "assistant", "content": None, "tool_calls": [call]}
    lab = Lab(reply)
    provider = OpenRouterProvider(api_key="none", http_client=lab.client())
    answer = ask(engine.openrouter_model(api.partition(":")[2], provider))
    (body,) = lab.bodies
    assert body["reasoning"] == {"effort": effort}
    assert body["provider"] == {"only": [api.partition("@")[2]], "allow_fallbacks": False}
    if by_tool:
        (tool,) = body["tools"]
        schema = tool["function"]["parameters"]
        assert body["tool_choice"] != "auto"
    else:
        assert "tools" not in body
        schema = body["response_format"]["json_schema"]["schema"]
    assert schema["properties"]["ranking"]["items"]["enum"] == QUESTION.shown
    (message,) = body["messages"]
    assert message["content"] == PROMPT
    assert answer.usage == Usage(2000, 1500, 400, 300, 256)


def test_every_closed_model_is_checked_for_the_reasoning_it_is_sent() -> None:
    checked = [
        name for name, *_ in (*CLAUDE_REASONING, *GPT_REASONING, *GEMINI_REASONING, *OPENROUTER_REASONING)
    ]
    assert sorted(checked) == sorted(model.name for model in closed.read())
