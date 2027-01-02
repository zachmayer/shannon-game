from dataclasses import replace
from datetime import UTC, date, datetime

import pytest
from stand_ins import post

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

["new-trained-earlier"]
api = "google:new-trained-earlier"
released = 2026-11-17
cutoff = 2026-10-31
usd = { input = 4, cache_read = 0.2, cache_write = 4, output = 20 }

["new-trained-in-the-month"]
api = "google:new-trained-in-the-month"
released = 2026-11-17
cutoff = 2026-11-01
usd = { input = 4, cache_read = 0.2, cache_write = 4, output = 20 }

["new-supposed-earlier"]
api = "google:new-supposed-earlier"
released = 2026-11-17
supposed_cutoff = 2026-10-31
usd = { input = 4, cache_read = 0.2, cache_write = 4, output = 20 }
"""
NOVEMBER = [post("a", "# A")]


def test_a_model_is_its_api_name_release_date_prices_and_cutoff_if_stated() -> None:
    old, new, earlier, _in_the_month, supposed = closed.parse(TOML)
    assert old == ClosedModel("old", "anthropic:old", date(2026, 10, 31), 4, 0.2, 5, 20, cutoff=None)
    assert (old.lab, new.lab, earlier.lab) == ("Anthropic", "OpenAI", "Google")
    assert earlier.cutoff == date(2026, 10, 31)
    assert (supposed.cutoff, supposed.supposed_cutoff) == (None, date(2026, 10, 31))


def test_cost_prices_cached_tokens_apart_from_the_rest_of_the_input() -> None:
    old = closed.parse(TOML)[0]
    # 1,000,000 tokens read: 600,000 from the cache, 300,000 written to it, 100,000 plain. 10,000 written.
    usage = Usage(
        input_tokens=1_000_000,
        cache_read_tokens=600_000,
        cache_write_tokens=300_000,
        output_tokens=10_000,
        reasoning_tokens=4_000,  # of the 10,000
    )
    assert old.usd(usage) == pytest.approx(0.1 * 4 + 0.6 * 0.2 + 0.3 * 5 + 0.01 * 20)


def test_only_models_trained_before_the_documents_month_may_be_chosen() -> None:
    models = closed.parse(TOML)
    assert [model.name for model in closed.choose(models, ("old",), NOVEMBER)] == ["old"]
    assert [model.name for model in closed.choose(models, ("old", "old"), NOVEMBER)] == ["old"]  # asked once
    # released in the month: only its lab's word that its training data ends before the month lets it in
    chosen = closed.choose(models, ("new-trained-earlier", "old"), NOVEMBER)
    assert [model.name for model in chosen] == ["new-trained-earlier", "old"]
    (supposed,) = closed.choose(models, ("new-supposed-earlier",), NOVEMBER)  # or Zach's guess that it does
    assert supposed.name == "new-supposed-earlier"
    with pytest.raises(ValueError, match=r"Released on or after 2026-11-01.* cutoff in .*: new$"):
        closed.choose(models, ("old", "new"), NOVEMBER)
    with pytest.raises(ValueError, match=r": new-trained-in-the-month$"):
        closed.choose(models, ("new-trained-in-the-month",), NOVEMBER)
    with pytest.raises(ValueError, match="Not in"):
        closed.choose(models, ("other",), NOVEMBER)


def test_documents_must_share_a_month() -> None:
    mixed = [*NOVEMBER, replace(NOVEMBER[0], published=datetime(2026, 12, 1, tzinfo=UTC))]
    with pytest.raises(ValueError, match="one month"):
        closed.month_began(mixed)


def test_the_committed_models_parse() -> None:
    models = closed.read()
    assert len({model.name for model in models}) == len(models)
    assert {model.lab for model in models} == {*closed.LABS.values(), *closed.OPENROUTER_LABS.values()}
