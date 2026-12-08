"""The chart: each closed model's score against what it cost, with the Pareto frontier (the models no
other model beats on both) and the three labs marked. It is drawn as everything-is-tokens draws its chart
of score against size, with that chart's own frontier, label fitting and SVG writer."""

from pathlib import Path

from adjustText import adjust_text
from everything_is_tokens.chart import INK, MARKER, MUTED, RULE, SURFACE, fitting, marker_boxes, pareto, save
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter, LogLocator, NullLocator
from pandas import DataFrame

# The labs: each has its own color and its own marker, so neither carries the lab alone. The diamond and
# the square are sized to cover what the circle does.
LAB_STYLES = {
    "Anthropic": ("#f47230", "o", 8),
    "Google": ("#257de0", "D", 7),
    "OpenAI": ("#00b894", "s", 7.5),
}
MOST = 0.5  # a model that thought before more of its answers than this is hollow


def cost_chart(models: DataFrame, path: Path) -> None:
    """An SVG scatter of score against usd_per_1000, one point per row (index: the model; columns score,
    thought, usd_per_1000, lab, one of LAB_STYLES, and released), the frontier as a step line with its
    models named where a label fits; the table names them all. A model that thought before most of its
    answers is hollow. Each point's title says which model it is: a browser shows it when the pointer is on
    the point. The log scale spreads out the cheap models. The SVG is byte-identical for the same rows."""
    points = {
        name: (cost, score)
        for name, cost, score in zip(models.index, models["usd_per_1000"], models["score"], strict=True)
    }
    # pareto takes points where lower is better on both
    frontier = pareto({name: (cost, -score) for name, (cost, score) in points.items()})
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
                f"{row.Index}: score {row.score:.3f}, ${row.usd_per_1000:,.2f} per 1,000 documents, "
                f"{lab}, released {row.released}"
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
    # A frontier has nothing cheaper and better than it, so each label starts there, off its point's corner.
    texts = [
        axes.text(*points[name], name, fontsize=8, color=INK, ha="right", va="bottom") for name in frontier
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
