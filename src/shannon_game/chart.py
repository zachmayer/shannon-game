"""The chart: each closed model's score against what it cost, with the Pareto frontier (the models no
other model beats on both), the models whose intervals reach it, and the labs marked. And the Opus chart: each
Claude Opus's score by its release date."""

import itertools
from datetime import date
from html import escape
from io import StringIO

import matplotlib as mpl
import numpy as np
from matplotlib.axes import Axes
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.dates import DateFormatter, MonthLocator, date2num
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
from matplotlib.markers import MarkerStyle
from matplotlib.ticker import FuncFormatter, LogLocator, NullLocator
from matplotlib.transforms import Bbox
from pandas import DataFrame

from shannon_game.labels import Label, place

INK = "#191919"  # text stays in the ink colors, whatever it labels
MUTED = "#666666"  # and the frontier line, which belongs to no lab
RULE = "#9c9c9c"
SURFACE = "#ffffff"
MARKER = 4  # half a marker, in points; labels keep a point further off
LEADER = 8  # how far off a label is, in points, before a thin line joins it to its point
MOSTLY = 0.5  # the share of its answers a model thought before, from which its marker is hollow
HOLLOW = "Thinks before it answers"  # the legend's words for that
ALPHA = 0.8  # points and intervals, so where two overlap both show
DIME = 0.1
# The labs: each has its own color and its own marker, so neither carries the lab alone. The diamond and
# the square are sized to cover what the circle does.
LAB_STYLES = {
    "Anthropic": ("#f47230", "o", 8),
    "Google": ("#257de0", "D", 7),
    "OpenAI": ("#00b894", "s", 7.5),
}
OTHER, OTHER_STYLE = "Other labs", ("#8e44ad", "^", 8)  # every other lab's; a point's title says which
# A white edge around the SVG's text, so a line behind it doesn't cross it out.
HALO = f"text {{paint-order: stroke; stroke: {SURFACE}; stroke-width: 3px}}"


def pareto(points: dict[str, tuple[float, float]]) -> list[str]:
    """The names of the (cost, score) points that no other point matches or beats on both, cheapest first."""
    frontier, best = [], float("-inf")
    for name, (_, score) in sorted(points.items(), key=lambda item: (item[1][0], -item[1][1])):
        if score > best:
            frontier.append(name)
            best = score
    return frontier


def contenders(models: DataFrame) -> list[str]:
    """The models on the frontier, and those whose interval reaches as high as it is at their cost, cheapest
    first."""
    by_cost = models.sort_values(["usd_per_1000", "score"], ascending=[True, False])
    return list(by_cost.index[by_cost["high"] >= by_cost["score"].cummax()])


def cost_chart(models: DataFrame, *, unit: str, x_label: str, y_label: str, source: str | None) -> str:
    """An SVG scatter of score against usd_per_1000, the cost per 1,000 of the unit (documents, or
    questions), one point per row (index: the model; columns score, low, high, usd_per_1000, lab, and
    released and thought if known), the frontier as a step line. The contenders have their intervals, low to
    high, and are named. A model that thought before most of its answers has a hollow marker. Each point's
    title says which model it is: a browser shows it when the pointer is on the point. The log scale spreads
    out the cheap models. The SVG's text is byte-identical for the same rows and labels. Its metadata names
    the source it was drawn from, if given: an address that draws it again."""
    points = {
        name: (cost, score)
        for name, cost, score in zip(models.index, models["usd_per_1000"], models["score"], strict=True)
    }
    frontier, named = pareto(points), contenders(models)
    figure = Figure(figsize=(9, 8), facecolor=SURFACE)
    FigureCanvasAgg(figure)  # labels are measured with this canvas's renderer
    axes = figure.add_subplot()
    axes.set_xscale("log")
    axes.xaxis.set_major_locator(LogLocator(subs=(1.0, 2.0, 5.0)))
    axes.xaxis.set_minor_locator(NullLocator())
    axes.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"${value:g}"))
    axes.step(
        [points[name][0] for name in frontier],
        [points[name][1] for name in frontier],
        where="post",
        color=MUTED,
        linewidth=2,
        zorder=1,
    )
    titles: dict[str, str] = {}  # each point's group in the SVG, and its title
    # each interval, its point, its ends, and how far its point's marker reaches, in points
    intervals: list[tuple[Line2D, tuple[float, float], tuple[float, float], float]] = []
    group = models["lab"].where(models["lab"].isin(list(LAB_STYLES)), OTHER)
    styles = {**LAB_STYLES, OTHER: OTHER_STYLE} if (group == OTHER).any() else LAB_STYLES
    for lab, (color, marker, size) in styles.items():
        axes.plot([], [], marker, markersize=size, color=color, alpha=ALPHA, label=lab)  # for the legend
        for row in models[group == lab].itertuples():
            gid = f"model_{len(titles) + 1}"
            released = f", released {row.released}" if "released" in models.columns else ""
            titles[gid] = (
                f"{row.Index}: score {row.score:.3f} ({row.low:.3f} to {row.high:.3f}), "
                f"{dollars(row.usd_per_1000)} per 1,000 {unit}, {row.lab}{released}"
            )
            if row.Index in named:
                at, ends = [row.usd_per_1000] * 2, [row.low, row.high]
                (interval,) = axes.plot(
                    at,
                    ends,
                    color=color,
                    linewidth=1.5,
                    alpha=ALPHA,
                    solid_capstyle="butt",
                    zorder=1.5,
                    gid=f"interval_{gid}",
                )
                intervals.append(
                    (interval, (row.usd_per_1000, row.score), (row.low, row.high), size * reach(marker))
                )
            axes.plot(  # a line of one point: the SVG gives each line a group, which can carry a title
                row.usd_per_1000,
                row.score,
                marker,
                markersize=size,
                markerfacecolor=SURFACE if thinks(row) else color,
                markeredgecolor=color,
                markeredgewidth=1.5 if thinks(row) else 0,
                alpha=ALPHA,
                zorder=2,
                gid=gid,
            )
    if any(thinks(row) for row in models.itertuples()):
        axes.plot([], [], "o", markersize=7, color=MUTED, markerfacecolor=SURFACE, label=HOLLOW)
    axes.set_xlabel(x_label, color=INK)
    axes.set_ylabel(y_label, color=INK)
    axes.tick_params(colors=MUTED)
    axes.grid(color="#e5e5e5", linewidth=0.5)
    axes.set_axisbelow(True)
    for side in ("top", "right"):
        axes.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        axes.spines[side].set_color(RULE)
    axes.margins(x=0.12)  # room for a label left of the cheapest model
    axes.legend(frameon=False, labelcolor=INK, loc="upper left")  # above the frontier, where no point can be
    figure.tight_layout()  # the axes take their final place before the labels are fitted into them
    axes.set_xlim(axes.get_xlim())  # and their scales stay put, so a marker's edge stays where it is
    axes.set_ylim(axes.get_ylim())
    for interval, point, ends, marker_reach in intervals:
        to_marker(axes, interval, point, ends, marker_reach)
    figure.canvas.draw()  # the legend takes its place, so labels can keep off it
    label_models(axes, models.loc[named], frontier, list(points.values()), drawn_lines(axes))
    return svg(figure, titles, source)


def thinks(row: object) -> bool:
    """Whether a row of cost_chart's is of a model that thought before most of its answers."""
    return getattr(row, "thought", 0.0) >= MOSTLY


def opus_chart(models: DataFrame) -> str:
    """An SVG of each model's score by its release date, joined by a line, with its interval, name and score:
    one row per model, as cost_chart's, all of them Claude Opus."""
    rows = models.sort_values("released")
    days = [float(date2num(date.fromisoformat(day))) for day in rows["released"]]
    color, marker, size = LAB_STYLES["Anthropic"]
    figure = Figure(figsize=(9, 5), facecolor=SURFACE)
    axes = figure.add_subplot()
    axes.plot(days, rows["score"], color=color, linewidth=2, marker=marker, markersize=size)
    axes.vlines(days, rows["low"], rows["high"], color=color, linewidth=1.5, alpha=0.5)
    for day, model, value, high in zip(days, rows.index, rows["score"], rows["high"], strict=True):
        name = str(model).removeprefix("claude-opus-").replace("-", ".")
        axes.annotate(
            f"Opus {name}\n{value:.3f}",
            (day, high),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
            color=INK,
        )
    axes.xaxis_date()
    axes.xaxis.set_major_locator(MonthLocator(interval=2))
    axes.xaxis.set_major_formatter(DateFormatter("%b %Y"))
    axes.set_xlabel("Release date", color=INK)
    axes.set_ylabel("Score", color=INK)
    axes.tick_params(colors=MUTED)
    axes.grid(axis="y", color="#e5e5e5", linewidth=0.5)
    axes.set_axisbelow(True)
    for side in ("top", "right"):
        axes.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        axes.spines[side].set_color(RULE)
    axes.margins(x=0.06, y=0.15)  # room for the labels
    figure.tight_layout()
    return svg(figure, {}, None)


def reach(marker: str) -> float:
    """How far above its centre a marker of size 1 reaches, in points."""
    style = MarkerStyle(marker)
    return float(style.get_path().transformed(style.get_transform()).get_extents().y1)


def to_marker(
    axes: Axes, interval: Line2D, point: tuple[float, float], ends: tuple[float, float], marker_reach: float
) -> None:
    """The interval, low to high, stopped at the edges of its point's marker, which reaches this many points
    above and below the point, so it meets the marker rather than showing through it."""
    (x, _), (low, high) = point, ends
    pixels = marker_reach * axes.figure.dpi / 72
    _, centre = axes.transData.transform(point)
    to_data = axes.transData.inverted()
    below, above = (float(to_data.transform((0.0, centre + way * pixels))[1]) for way in (-1, 1))
    interval.set_data([x] * 5, [min(low, below), below, float("nan"), above, max(high, above)])


def marker_boxes(axes: Axes, points: list[tuple[float, float]], reach: float) -> list[Bbox]:
    """The square reaching this many points (1/72 inch) each way from each point, in pixels."""
    pixels = reach * axes.figure.dpi / 72
    return [Bbox([centre - pixels, centre + pixels]) for centre in axes.transData.transform(points)]


def drawn_lines(axes: Axes) -> np.ndarray:
    """Points a pixel or two apart along each line drawn: the frontier's and the intervals'."""
    paths = [axes.transData.transform(np.asarray(line.get_path().vertices)) for line in axes.lines]
    pieces = [np.zeros((0, 2))]
    for path in paths:
        for start, end in itertools.pairwise(path):
            if np.isfinite([start, end]).all():
                steps = 2 + int(np.hypot(*(end - start)) // 2)
                pieces.append(np.linspace(start, end, steps))
    return np.concatenate(pieces)


def label_models(
    axes: Axes, named: DataFrame, frontier: list[str], points: list[tuple[float, float]], lines: np.ndarray
) -> None:
    """Name each of these models beside its point, joined to it by a thin line where the name is far off."""
    texts = [
        axes.text(
            0,
            0,
            str(name),
            fontsize=8,
            color=INK if name in frontier else MUTED,
            weight="bold" if name in frontier else "normal",
            ha="center",
            va="center",
            transform=None,
        )
        for name in named.index
    ]
    centres = axes.transData.transform(list(zip(named["usd_per_1000"], named["score"], strict=True)))
    # A frontier has nothing cheaper and better than it, so its labels go up and left, and the others' down
    # and right.
    wanted = [
        Label(
            (text.get_window_extent().width, text.get_window_extent().height),
            (float(x), float(y)),
            (-1, 1) if name in frontier else (1, -1),
        )
        for text, name, (x, y) in zip(texts, named.index, centres, strict=True)
    ]
    legend = axes.get_legend()
    taken = marker_boxes(axes, points, MARKER)
    if legend is not None:
        taken.append(legend.get_window_extent())
    to_data = axes.transData.inverted()
    for text, label, box in zip(texts, wanted, place(wanted, taken, lines, axes.bbox), strict=True):
        text.set_transform(axes.transData)
        x, y = to_data.transform(((box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2))
        text.set_position((float(x), float(y)))
        end = np.clip(label.point, box.min, box.max)
        if np.hypot(*(end - label.point)) > LEADER * axes.figure.dpi / 72:
            xs, ys = zip(*to_data.transform([label.point, end]), strict=True)
            axes.plot(xs, ys, color=RULE, linewidth=0.5, zorder=1.2)


def dollars(usd: float) -> str:
    """An amount as a chart's title gives it: to the cent, or to two figures below a DIME."""
    return f"${usd:,.2f}" if usd >= DIME else f"${usd:.2g}"


def svg(figure: Figure, titles: dict[str, str], source: str | None) -> str:
    """The same SVG text for the same figure, titles and source. The group with each id gets its title, which
    a browser shows as a tooltip when the pointer is on what the group draws."""
    drawn = StringIO()
    metadata = {"Date": None} if source is None else {"Date": None, "Source": source}
    with mpl.rc_context({"svg.hashsalt": "shannon-game", "svg.fonttype": "none"}):
        figure.savefig(drawn, format="svg", metadata=metadata)
    text = drawn.getvalue().replace("</style>", f"{HALO}</style>")
    for gid, title in titles.items():
        opened = f'<g id="{gid}">'
        text = text.replace(opened, f"{opened}<title>{escape(title, quote=False)}</title>")
    return text
