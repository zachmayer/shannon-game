from urllib.parse import parse_qsl

import pandas as pd
import pytest

from shannon_game.paid import link
from shannon_game.paid.link import Chart

MODELS = pd.DataFrame(
    {
        "lab": ["Anthropic", "OpenAI", "Google"],
        "usd_per_1000": [12.345678, 0.0123456, 250.0],
        "score": [0.512345, -0.25, 0.0],
        "low": [0.48, -0.3, -0.01],
        "high": [0.55, -0.2, 0.01],
    },
    index=["claude-x-1", "gpt-y.2", "gemini-z"],
)
CHART = Chart("2026-11", 3, 200, MODELS)
QUERY = (
    "set=2026-11&d=3&q=200&m=claude-x-1,anthropic,12.35,0.5123,0.48,0.55&m=gpt-y.2,openai,0.01235,-0.25,-0.3,-0.2"
    "&m=gemini-z,google,250,0,-0.01,0.01"
)


def pairs(query: str) -> list[tuple[str, str]]:
    """The query's pairs, as the site reads them."""
    return parse_qsl(query, keep_blank_values=True)


def test_a_charts_link_holds_each_number_to_four_figures_and_reads_back() -> None:
    assert link.query(CHART) == QUERY
    read = link.parse(pairs(QUERY))
    assert (read.month, read.documents, read.questions) == ("2026-11", 3, 200)
    assert list(read.models.index) == list(MODELS.index)
    assert list(read.models["lab"]) == list(MODELS["lab"])
    assert link.query(read) == QUERY


@pytest.mark.parametrize(
    "query",
    [
        "d=3&q=200&m=a,anthropic,1,0,0,0",  # no set
        "set=2026-11&set=2026-11&d=3&q=200&m=a,anthropic,1,0,0,0",  # two
        "set=2026-11&d=3&q=200",  # no model
        "set=2026-11&d=3&q=200&m=a,anthropic,1,0,0,0&x=1",  # a key it doesn't know
        "set=2026-13&d=3&q=200&m=a,anthropic,1,0,0,0",  # no such month
        "set=2026-11&d=51&q=200&m=a,anthropic,1,0,0,0",  # more documents than an upload holds
        "set=2026-11&d=0&q=200&m=a,anthropic,1,0,0,0",
        "set=2026-11&d=3&q=200&m=A,anthropic,1,0,0,0",  # a name in capitals
        "set=2026-11&d=3&q=200&m=a b,anthropic,1,0,0,0",
        "set=2026-11&d=3&q=200&m=<script>,anthropic,1,0,0,0",
        "set=2026-11&d=3&q=200&m=a,Anthropic,1,0,0,0",  # a lab's label, not its provider
        "set=2026-11&d=3&q=200&m=a,mistral,1,0,0,0",
        "set=2026-11&d=3&q=200&m=a,anthropic,1,0,0",  # a field short
        "set=2026-11&d=3&q=200&m=a,anthropic,1e3,0,0,0",  # not a plain decimal
        "set=2026-11&d=3&q=200&m=a,anthropic,nan,0,0,0",
        "set=2026-11&d=3&q=200&m=a,anthropic,0,0,0,0",  # free
        "set=2026-11&d=3&q=200&m=a,anthropic,1,0.5,0.6,0.7",  # the score outside its interval
        "set=2026-11&d=3&q=200&m=a,anthropic,1,1.5,1.5,1.5",  # above 1
        "set=2026-11&d=3&q=200&m=a,anthropic,1,0,0,0&m=a,openai,2,0,0,0",  # a name twice
        "set=2026-11&d=3&q=200"
        + "".join(f"&m=m{number},anthropic,1,0,0,0" for number in range(65)),  # too many
    ],
)
def test_a_link_with_anything_else_or_anything_out_of_bounds_draws_nothing(query: str) -> None:
    with pytest.raises(ValueError):
        link.parse(pairs(query))


def test_the_svg_names_its_link_as_its_source_and_says_what_it_counts() -> None:
    svg = link.draw(CHART, "https://paid.example.com/v1.svg?set=2026-11&d=3")
    assert "<dc:source>https://paid.example.com/v1.svg?set=2026-11&amp;d=3</dc:source>" in svg
    assert ">Score on 200 questions from 3 documents</text>" in svg
    assert ">Cost per 1,000 questions, at API list prices of November 2026</text>" in svg
    assert "claude-x-1: score 0.512 (0.480 to 0.550), $12.35 per 1,000 questions, Anthropic" in svg


def test_one_document_is_one_document() -> None:
    svg = link.draw(Chart("2026-11", 1, 200, MODELS), "https://paid.example.com/v1.svg")
    assert ">Score on 200 questions from 1 document</text>" in svg
