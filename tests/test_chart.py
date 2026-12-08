import re
from pathlib import Path

import pandas as pd
import pytest

from shannon_game.chart import LAB_STYLES, SURFACE, cost_chart

ROWS = pd.DataFrame(
    {
        "usd_per_1000": [2.0, 90.0, 40.0, 60.0],
        "score": [0.60, 0.85, 0.70, 0.65],
        "thought": [0.0, 0.5, 0.0, 0.0],
        "lab": ["Anthropic", "Anthropic", "OpenAI", "Google"],
        "released": ["2026-10-01", "2026-09-01", "2026-08-01", "2026-07-01"],
    },
    index=["cheap", "best", "middle", "beaten & co"],  # & is escaped in SVG
)


def test_the_chart_is_the_same_svg_every_time(tmp_path: Path) -> None:
    cost_chart(ROWS, tmp_path / "a.svg")
    cost_chart(ROWS, tmp_path / "b.svg")
    assert (tmp_path / "a.svg").read_bytes() == (tmp_path / "b.svg").read_bytes()
    svg = (tmp_path / "a.svg").read_text()
    for name in ("cheap", "middle", "best"):  # the frontier: nothing is cheaper and better
        assert f">{name}</text>" in svg
    assert ">beaten &amp; co</text>" not in svg  # only the frontier is named
    assert "Cost per 1,000 documents, at list prices" in svg
    assert "a random ranking gets 0" in svg
    assert "Pareto frontier" in svg
    for lab, (color, _marker, _size) in LAB_STYLES.items():  # the legend names each lab, in its own color
        assert f">{lab}</text>" in svg
        assert color in svg


def test_every_point_has_one_title_saying_which_model_it_is(tmp_path: Path) -> None:
    cost_chart(ROWS, tmp_path / "a.svg")
    titles = re.findall(r"<title>(.*?)</title>", (tmp_path / "a.svg").read_text())
    assert sorted(titles) == [
        "beaten &amp; co: score 0.650, $60.00 per 1,000 documents, Google, released 2026-07-01",
        "best: score 0.850, $90.00 per 1,000 documents, Anthropic, released 2026-09-01",
        "cheap: score 0.600, $2.00 per 1,000 documents, Anthropic, released 2026-10-01",
        "middle: score 0.700, $40.00 per 1,000 documents, OpenAI, released 2026-08-01",
    ]


@pytest.mark.parametrize(("thought", "hollow"), [(0.0, False), (0.5, False), (0.51, True), (1.0, True)])
def test_a_model_that_thought_before_most_of_its_answers_is_hollow(
    tmp_path: Path, *, thought: float, hollow: bool
) -> None:
    cost_chart(ROWS.assign(thought=[0.0, 0.0, thought, 0.0]), tmp_path / "a.svg")
    svg = (tmp_path / "a.svg").read_text()
    (point,) = re.findall(r'<g id="model_\d">\s*<title>middle:.*?</g>\s*</g>', svg, re.DOTALL)
    color, _marker, _size = LAB_STYLES["OpenAI"]
    fill, edge = (SURFACE, color) if hollow else (color, SURFACE)
    assert f"fill: {fill}; stroke: {edge}" in point
