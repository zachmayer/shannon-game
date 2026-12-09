"""The chart: each closed model's score against what it cost, with the Pareto frontier (the models no
other model beats on both), the models whose intervals reach it, and the three labs marked."""

from html import escape
from io import StringIO
from pathlib import Path

import matplotlib as mpl
from adjustText import adjust_text
from matplotlib.axes import Axes
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter, LogLocator, NullLocator
from matplotlib.transforms import Bbox
from pandas import DataFrame

from shannon_game.score import LEVEL

INK = "#191919"  # text stays in the ink colors, whatever it labels
MUTED = "#666666"  # and the frontier line, which belongs to no lab
RULE = "#9c9c9c"
SURFACE = "#ffffff"
MARKER = 4  # half a marker, in points; its ring reaches a point further
# The labs: each has its own color and its own marker, so neither carries the lab alone. The diamond and
# the square are sized to cover what the circle does.
LAB_STYLES = {
    "Anthropic": ("#f47230", "o", 8),
    "Google": ("#257de0", "D", 7),
    "OpenAI": ("#00b894", "s", 7.5),
}
MOST = 0.5  # a model that thought before more of its answers than this is hollow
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


def cost_chart(models: DataFrame, path: Path) -> None:
    """An SVG scatter of score against usd_per_1000, one point per row (index: the model; columns score, low,
    high, thought, usd_per_1000, lab, one of LAB_STYLES, and released), the frontier as a step line. The
    contenders have their intervals, low to high, and are named where a label fits; the table names every
    model. A model that thought before most of its answers is hollow. Each point's title says which model it
    is: a browser shows it when the pointer is on the point. The log scale spreads out the cheap models. The
    SVG is byte-identical for the same rows."""
    points = {
        name: (cost, score)
        for name, cost, score in zip(models.index, models["usd_per_1000"], models["score"], strict=True)
    }
    frontier, named = pareto(points), contenders(models)
    figure = Figure(figsize=(9, 8), facecolor=SURFACE)
    FigureCanvasAgg(figure)  # adjust_text measures labels with this canvas's renderer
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
        label="Pareto frontier",
    )
    titles: dict[str, str] = {}  # each point's group in the SVG, and its title
    for lab, (color, marker, size) in LAB_STYLES.items():
        axes.plot([], [], marker, markersize=size, color=color, label=lab)  # for the legend
        for row in models[models["lab"] == lab].itertuples():
            gid = f"model_{len(titles) + 1}"
            fill, edge = (SURFACE, color) if row.thought > MOST else (color, SURFACE)
            titles[gid] = (
                f"{row.Index}: score {row.score:.3f} ({row.low:.3f} to {row.high:.3f}), "
                f"${row.usd_per_1000:,.2f} per 1,000 documents, {lab}, released {row.released}"
            )
            if row.Index in named:
                at, ends = [row.usd_per_1000] * 2, [row.low, row.high]
                axes.plot(
                    at,
                    ends,
                    color=color,
                    linewidth=1.5,
                    solid_capstyle="butt",
                    zorder=1.5,
                    gid=f"interval_{gid}",
                )
            axes.plot(  # a line of one point: the SVG gives each line a group, which can carry a title
                row.usd_per_1000,
                row.score,
                marker,
                markersize=size,
                markerfacecolor=fill,
                markeredgecolor=edge,
                markeredgewidth=2,
                zorder=2,
                gid=gid,
            )
    hollow = "Hollow: thought before most answers"
    axes.plot([], [], "o", color=SURFACE, markeredgecolor=MUTED, markeredgewidth=2, label=hollow)
    axes.plot([], [], "|", color=MUTED, markersize=12, label=f"{LEVEL:.0%} confidence interval")
    axes.set_xlabel("Cost per 1,000 documents, at list prices", color=INK)
    axes.set_ylabel("Score (a random ranking gets 0)", color=INK)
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
    # A frontier has nothing cheaper and better than it, so its labels start there, left of their intervals'
    # tops. The other labels start on the other side, below and right of their points.
    texts = [
        axes.text(
            row.usd_per_1000,
            row.high,
            row.Index,
            fontsize=8,
            color=INK,
            weight="bold",
            ha="right",
            va="bottom",
        )
        if row.Index in frontier
        else axes.text(row.usd_per_1000, row.score, row.Index, fontsize=8, color=MUTED, ha="left", va="top")
        for row in models.loc[named].itertuples()
    ]
    placed = list(points.values())
    to_data = axes.transData.inverted()  # adjust_text takes the boxes to avoid in data coordinates
    labels, leaders = adjust_text(  # labels move off each other and off every marker and its ring
        texts,
        objects=[box.transformed(to_data) for box in marker_boxes(axes, placed, MARKER + 1)],
        ax=axes,
        expand=(1.2, 1.8),  # the room each label keeps, as a multiple of its width and height
        force_pull=(0.005, 0.005),  # half adjust_text's pull back to the point: a clear label stays put
        prevent_crossings=False,  # adjust_text calls it experimental, and it left more labels colliding
        iter_lim=500,  # a fixed number of passes, not adjust_text's default one second, so the SVG repeats
        arrowprops={"arrowstyle": "-", "color": RULE, "linewidth": 0.5},
    )
    fits = fitting([label.get_window_extent() for label in labels], marker_boxes(axes, placed, MARKER))
    dropped = [label for label, fit in zip(labels, fits, strict=True) if not fit]  # the table names them
    for artist in [*dropped, *(leader for leader in leaders if leader.patchA in dropped)]:
        artist.remove()
    save(figure, path, titles)


def marker_boxes(axes: Axes, points: list[tuple[float, float]], reach: float) -> list[Bbox]:
    """The square reaching this many points (1/72 inch) each way from each point, in pixels."""
    pixels = reach * axes.figure.dpi / 72
    return [Bbox([centre - pixels, centre + pixels]) for centre in axes.transData.transform(points)]


def fitting(labels: list[Bbox], markers: list[Bbox]) -> list[bool]:
    """Whether each label's box fits, in order: it overlaps no marker and no label that fit before it.
    adjust_text gets most labels clear; one it leaves on a marker or on another label isn't drawn."""
    taken, fits = list(markers), []
    for box in labels:
        fits.append(not any(box.overlaps(other) for other in taken))
        if fits[-1]:
            taken.append(box)
    return fits


def save(figure: Figure, path: Path, titles: dict[str, str]) -> None:
    """The same SVG bytes for the same figure and titles. The group with each id gets its title, which a
    browser shows as a tooltip when the pointer is on what the group draws."""
    drawn = StringIO()
    with mpl.rc_context({"svg.hashsalt": "shannon-game", "svg.fonttype": "none"}):
        figure.savefig(drawn, format="svg", metadata={"Date": None})
    svg = drawn.getvalue().replace("</style>", f"{HALO}</style>")
    for gid, title in titles.items():
        opened = f'<g id="{gid}">'
        svg = svg.replace(opened, f"{opened}<title>{escape(title, quote=False)}</title>")
    path.write_text(svg, encoding="utf-8")
