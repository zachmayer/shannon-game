from datetime import date

import pytest
from everything_is_tokens import inputs

from shannon_game import closed
from shannon_game.closed import ClosedModel, Usage

TOML = """
["old"]
api = "anthropic:old"
released = 2026-10-31
usd = { input = 4, cache_read = 0.2, cache_write = 5, output = 20 }

["new"]
api = "openai:new"
released = 2026-11-01
usd = { input = 8, cache_read = 0.4, cache_write = 10, output = 40 }
"""
NOVEMBER = [inputs.Document("a", "# A", published="2026-11-17T00:00:00+00:00")]


def test_a_model_is_its_api_name_release_date_and_prices() -> None:
    old, new = closed.parse(TOML)
    assert old == ClosedModel("old", "anthropic:old", date(2026, 10, 31), 4, 0.2, 5, 20)
    assert (old.lab, new.lab) == ("anthropic", "openai")


def test_cost_prices_cached_tokens_apart_from_the_rest_of_the_input() -> None:
    old, _new = closed.parse(TOML)
    # 1,000,000 tokens read: 600,000 from the cache, 300,000 written to it, 100,000 plain. 10,000 written.
    usage = Usage(
        input_tokens=1_000_000, cache_read_tokens=600_000, cache_write_tokens=300_000, output_tokens=10_000
    )
    assert old.usd(usage) == pytest.approx(0.1 * 4 + 0.6 * 0.2 + 0.3 * 5 + 0.01 * 20)


def test_only_models_released_before_the_documents_month_may_be_chosen() -> None:
    models = closed.parse(TOML)
    assert [model.name for model in closed.choose(models, ("old",), NOVEMBER)] == ["old"]
    assert [model.name for model in closed.choose(models, ("old", "old"), NOVEMBER)] == ["old"]  # asked once
    with pytest.raises(ValueError, match="Released on or after 2026-11-01"):
        closed.choose(models, ("old", "new"), NOVEMBER)
    with pytest.raises(ValueError, match="Not in"):
        closed.choose(models, ("other",), NOVEMBER)


def test_documents_must_share_a_month() -> None:
    mixed = [*NOVEMBER, inputs.Document("b", "# B", published="2026-12-01T00:00:00+00:00")]
    with pytest.raises(ValueError, match="one month"):
        closed.month_began(mixed)


def test_the_committed_models_parse() -> None:
    models = closed.parse(closed.MODELS.read_text())
    assert len({model.name for model in models}) == len(models)
    assert {model.lab for model in models} == {"anthropic", "openai", "google"}
