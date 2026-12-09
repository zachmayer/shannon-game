import re
from pathlib import Path

import pandas as pd
import pytest
from hypothesis import given
from hypothesis import strategies as st
from matplotlib.transforms import Bbox

from shannon_game.chart import LAB_STYLES, SURFACE, contenders, cost_chart, fitting, pareto

COSTS_AND_SCORES = st.dictionaries(
    st.text(alphabet="abcdefgh", min_size=1, max_size=3),
    st.tuples(st.integers(1, 20).map(float), st.integers(1, 20).map(float)),
    min_size=1,
    max_size=12,
)

ROWS = pd.DataFrame(
    {
        "usd_per_1000": [2.0, 90.0, 40.0, 60.0],
        "score": [0.60, 0.85, 0.70, 0.65],
        "low": [0.57, 0.82, 0.67, 0.62],
        "high": [0.63, 0.88, 0.73, 0.68],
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
    frontier = ("cheap", "middle", "best")  # nothing is cheaper and better
    for name in frontier:
        assert f">{name}</text>" in svg
    assert ">beaten &amp; co</text>" not in svg  # only the frontier is named and has intervals
    assert svg.count('<g id="interval_') == len(frontier)
    assert "Cost per 1,000 documents, at list prices" in svg
    assert "a random ranking gets 0" in svg
    assert "Pareto frontier" in svg
    assert "80% confidence interval" in svg
    for lab, (color, _marker, _size) in LAB_STYLES.items():  # the legend names each lab, in its own color
        assert f">{lab}</text>" in svg
        assert color in svg


def test_a_model_whose_interval_reaches_the_frontier_is_named_too(tmp_path: Path) -> None:
    cost_chart(ROWS.assign(high=[0.63, 0.88, 0.73, 0.70]), tmp_path / "a.svg")
    svg = (tmp_path / "a.svg").read_text()
    assert ">beaten &amp; co</text>" in svg
    assert svg.count('<g id="interval_') == len(ROWS)


def test_every_point_has_one_title_saying_which_model_it_is(tmp_path: Path) -> None:
    cost_chart(ROWS, tmp_path / "a.svg")
    titles = re.findall(r"<title>(.*?)</title>", (tmp_path / "a.svg").read_text())
    assert sorted(titles) == [
        "beaten &amp; co: score 0.650 (0.620 to 0.680), $60.00 per 1,000 documents, Google, "
        "released 2026-07-01",
        "best: score 0.850 (0.820 to 0.880), $90.00 per 1,000 documents, Anthropic, released 2026-09-01",
        "cheap: score 0.600 (0.570 to 0.630), $2.00 per 1,000 documents, Anthropic, released 2026-10-01",
        "middle: score 0.700 (0.670 to 0.730), $40.00 per 1,000 documents, OpenAI, released 2026-08-01",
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


def beats(a: tuple[float, float], b: tuple[float, float]) -> bool:
    return a[0] <= b[0] and a[1] >= b[1] and a != b


@given(COSTS_AND_SCORES)
def test_the_frontier_is_exactly_the_unbeaten_points(points: dict[str, tuple[float, float]]) -> None:
    frontier = pareto(points)
    for name in frontier:
        assert not any(beats(other, points[name]) for other in points.values())
    for name in set(points) - set(frontier):
        assert any(beats(points[best], points[name]) or points[best] == points[name] for best in frontier)
    costs = [points[name][0] for name in frontier]
    assert costs == sorted(costs)


@given(COSTS_AND_SCORES)
def test_the_contenders_are_the_models_whose_intervals_reach_the_frontier(
    points: dict[str, tuple[float, float]],
) -> None:
    models = pd.DataFrame(list(points.values()), index=list(points), columns=["usd_per_1000", "score"])
    named = contenders(models.assign(high=models["score"] + 2))
    for name, (cost, score) in points.items():
        best = max(other for price, other in points.values() if price <= cost)
        assert (name in named) == (score + 2 >= best)
    assert set(pareto(points)) <= set(named)


def test_a_label_left_on_a_marker_or_on_a_kept_label_does_not_fit() -> None:
    marker = Bbox([[0, 0], [8, 8]])
    on_marker = Bbox([[6, 6], [40, 16]])
    clear = Bbox([[10, 20], [50, 30]])
    on_clear = Bbox([[45, 25], [90, 35]])
    on_the_dropped_one_only = Bbox([[20, 9], [60, 18]])
    labels = [on_marker, clear, on_clear, on_the_dropped_one_only]
    assert fitting(labels, [marker]) == [False, True, False, True]
