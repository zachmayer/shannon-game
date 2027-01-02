import itertools
import re

import numpy as np
import pandas as pd
from hypothesis import given
from hypothesis import strategies as st
from matplotlib.transforms import Bbox

from shannon_game.chart import (
    HOLLOW,
    LAB_STYLES,
    OTHER,
    contenders,
    cost_chart,
    dollars,
    opus_chart,
    pareto,
)
from shannon_game.labels import Label, place
from shannon_game.report import CHART, CLOSED_SCORES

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
        "lab": ["Anthropic", "Anthropic", "OpenAI", "Google"],
        "released": ["2026-10-01", "2026-09-01", "2026-08-01", "2026-07-01"],
    },
    index=["cheap", "best", "middle", "beaten & co"],  # & is escaped in SVG
)


def drawn(rows: pd.DataFrame, source: str | None = None) -> str:
    """The month's chart of the rows."""
    return cost_chart(
        rows,
        unit="documents",
        x_label="Cost per 1,000 documents, at API list prices",
        y_label="Score",
        source=source,
    )


def test_the_chart_is_the_same_svg_every_time() -> None:
    svg = drawn(ROWS)
    assert drawn(ROWS) == svg
    frontier = ("cheap", "middle", "best")  # nothing is cheaper and better
    for name in frontier:
        assert f">{name}</text>" in svg
    assert ">beaten &amp; co</text>" not in svg  # only the frontier is named and has intervals
    assert svg.count('<g id="interval_') == len(frontier)
    assert "Cost per 1,000 documents, at API list prices" in svg
    assert ">Score</text>" in svg
    assert "Pareto frontier" not in svg  # the legend names the labs and nothing else
    assert "confidence interval" not in svg
    for lab, (color, _marker, _size) in LAB_STYLES.items():  # each in its own color
        assert f">{lab}</text>" in svg
        assert color in svg


def test_a_model_whose_interval_reaches_the_frontier_is_named_too() -> None:
    svg = drawn(ROWS.assign(high=[0.63, 0.88, 0.73, 0.70]))
    assert ">beaten &amp; co</text>" in svg
    assert svg.count('<g id="interval_') == len(ROWS)


def test_every_point_has_one_title_saying_which_model_it_is() -> None:
    titles = re.findall(r"<title>(.*?)</title>", drawn(ROWS))
    assert sorted(titles) == [
        "beaten &amp; co: score 0.650 (0.620 to 0.680), $60.00 per 1,000 documents, Google, "
        "released 2026-07-01",
        "best: score 0.850 (0.820 to 0.880), $90.00 per 1,000 documents, Anthropic, released 2026-09-01",
        "cheap: score 0.600 (0.570 to 0.630), $2.00 per 1,000 documents, Anthropic, released 2026-10-01",
        "middle: score 0.700 (0.670 to 0.730), $40.00 per 1,000 documents, OpenAI, released 2026-08-01",
    ]


def test_a_lab_without_a_style_of_its_own_is_drawn_as_another_lab() -> None:
    svg = drawn(ROWS.assign(lab=["Anthropic", "DeepSeek", "OpenAI", "Google"]))
    assert f">{OTHER}</text>" in svg
    assert "$90.00 per 1,000 documents, DeepSeek" in svg
    assert OTHER not in drawn(ROWS)


def test_only_a_model_that_mostly_thinks_has_a_hollow_marker_and_the_legend_says_so() -> None:
    thought = drawn(ROWS.assign(thought=[0.0, 0.09, 1.0, 0.0]))
    assert f">{HOLLOW}</text>" in thought
    plain = drawn(ROWS.assign(thought=[0.0, 0.09, 0.0, 0.0]))
    assert plain == drawn(ROWS)
    assert HOLLOW not in plain
    marker = r'<g id="model_\d+"><title>middle:.*?</g>\s*</g>'
    hollow, filled = (re.search(marker, svg, re.DOTALL) for svg in (thought, plain))
    assert hollow is not None
    assert filled is not None
    assert hollow[0] != filled[0]


def test_the_opus_chart_names_each_model_with_its_score() -> None:
    rows = ROWS.iloc[:2].set_axis(["claude-opus-5-5", "claude-opus-5"])
    svg = opus_chart(rows)
    assert opus_chart(rows) == svg
    for text in ("Opus 5.5", "0.600", "Opus 5", "0.850"):
        assert f">{text}</text>" in svg


def test_a_chart_without_release_dates_names_its_source_and_its_unit() -> None:
    svg = cost_chart(
        ROWS.drop(columns="released").assign(usd_per_1000=[0.0126, 9.0, 4.0, 6.0]),
        unit="questions",
        x_label="Cost per 1,000 questions",
        y_label="Score on 200 questions",
        source="https://example.com/v1.svg?q=200",
    )
    titles = re.findall(r"<title>(.*?)</title>", svg)
    assert "cheap: score 0.600 (0.570 to 0.630), $0.013 per 1,000 questions, Anthropic" in titles
    assert "<dc:source>https://example.com/v1.svg?q=200</dc:source>" in svg
    assert ">Score on 200 questions</text>" in svg


def test_an_amount_is_to_the_cent_or_two_figures_below_a_dime() -> None:
    assert [dollars(usd) for usd in (1234.5, 0.1, 0.0999, 0.0126)] == ["$1,234.50", "$0.10", "$0.1", "$0.013"]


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


def test_labels_keep_off_markers_each_other_and_the_frames_edge() -> None:
    frame = Bbox([[0, 0], [400, 300]])
    points = [
        (200.0 + 9 * step, 150.0 + 4 * step) for step in range(8)
    ]  # a crowd, each too close to the next
    markers = [Bbox([[x - 5, y - 5], [x + 5, y + 5]]) for x, y in points]
    labels = [Label((90, 11), point, (1, -1)) for point in points]
    boxes = place(labels, markers, np.zeros((0, 2)), frame)
    again = place(labels, markers, np.zeros((0, 2)), frame)
    assert [tuple(box.extents) for box in boxes] == [tuple(box.extents) for box in again]
    for box in boxes:
        assert frame.containsx(box.x0) and frame.containsx(box.x1)
        assert frame.containsy(box.y0) and frame.containsy(box.y1)
        assert not any(box.overlaps(marker) for marker in markers)
    assert not any(one.overlaps(other) for one, other in itertools.combinations(boxes, 2))


def test_the_committed_chart_names_every_contender() -> None:
    chart = CHART.read_text()
    for name in contenders(pd.read_csv(CLOSED_SCORES, index_col="model")):
        assert f">{name}</text>" in chart
