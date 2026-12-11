"""The chart's link: /v1.svg and a query that holds every number on the chart, so the chart is whatever its
link says. Anyone may edit one, which only changes their own chart. parse bounds every field and takes no
free text, and the SVG it draws holds its link."""

import re
from dataclasses import dataclass
from datetime import date
from urllib.parse import urlencode

import pandas as pd

from shannon_game.chart import cost_chart
from shannon_game.closed import LABS

PATH = "/v1.svg"
PROVIDERS = {label: provider for provider, label in LABS.items()}  # "Anthropic": "anthropic"
MONTH = re.compile(r"20\d\d-(0[1-9]|1[0-2])")
NAME = re.compile(r"[a-z0-9][a-z0-9.\-]{0,47}")
COUNT = re.compile(r"[1-9]\d{0,3}")  # documents or questions
NUMBER = re.compile(r"-?(\d{1,6}(\.\d{0,6})?|\.\d{1,6})")
MOST_MODELS = 64
MOST_DOCUMENTS = 50
MOST_COST = 999_999.0  # dollars per 1,000 questions
FIELDS = ("name", "lab", "cost", "score", "low", "high")  # of an m


@dataclass(frozen=True)
class Chart:
    month: str  # the panel's: its models and list prices
    documents: int
    questions: int
    # A row per model, index its name: lab (a label in LABS), usd_per_1000 (questions), score, low, high.
    models: pd.DataFrame


def figure(value: float) -> str:
    """A number to four significant figures, as a plain decimal."""
    return f"{float(f'{value:.4g}'):f}".rstrip("0").rstrip(".")


def query(chart: Chart) -> str:
    """The link's query: set, d and q, then an m for each model: name, lab, cost, score, low and high."""
    pairs = [("set", chart.month), ("d", str(chart.documents)), ("q", str(chart.questions))]
    for name, row in chart.models.iterrows():
        values = (row["usd_per_1000"], row["score"], row["low"], row["high"])
        fields = [str(name), PROVIDERS[str(row["lab"])], *map(figure, values)]
        pairs.append(("m", ",".join(fields)))
    return urlencode(pairs, safe=",")


def parse(pairs: list[tuple[str, str]]) -> Chart:
    """The chart a query describes. ValueError if it holds anything else, or anything out of bounds."""
    keys = [key for key, _ in pairs]
    if (
        sorted(set(keys)) != ["d", "m", "q", "set"]
        or [keys.count(key) for key in ("set", "d", "q")] != [1] * 3
    ):
        msg = "A chart's link has one set, one d, one q, and an m for each model"
        raise ValueError(msg)
    values = dict(pair for pair in pairs if pair[0] != "m")
    listed = [value for key, value in pairs if key == "m"]
    if not (
        MONTH.fullmatch(values["set"])
        and COUNT.fullmatch(values["d"])
        and COUNT.fullmatch(values["q"])
        and int(values["d"]) <= MOST_DOCUMENTS
        and len(listed) <= MOST_MODELS
    ):
        msg = "The link's set, d or q is out of bounds, or it has too many models"
        raise ValueError(msg)
    rows = [model_row(value) for value in listed]
    names = [name for name, *_ in rows]
    if len(set(names)) != len(names):
        msg = "The link names a model twice"
        raise ValueError(msg)
    columns = ["lab", "usd_per_1000", "score", "low", "high"]
    models = pd.DataFrame([fields for _, *fields in rows], index=names, columns=columns)
    return Chart(values["set"], int(values["d"]), int(values["q"]), models)


def model_row(value: str) -> tuple[str, str, float, float, float, float]:
    """One m: a model's name, lab label, cost per 1,000 questions, score, and the interval's low and high."""
    fields = value.split(",")
    if len(fields) != len(FIELDS) or not NAME.fullmatch(fields[0]) or fields[1] not in LABS:
        msg = "A model is its name, its lab, its cost, its score and its interval's low and high"
        raise ValueError(msg)
    if not all(NUMBER.fullmatch(field) for field in fields[2:]):
        msg = "A model's cost, score and interval are plain decimals"
        raise ValueError(msg)
    cost, score, low, high = map(float, fields[2:])
    if not (0 < cost <= MOST_COST and -1 <= low <= score <= high <= 1):
        msg = "A model's cost is positive, and its score lies within its interval, within -1 to 1"
        raise ValueError(msg)
    return fields[0], LABS[fields[1]], cost, score, low, high


def draw(chart: Chart, source: str) -> str:
    """The chart's SVG: its source is the link that drew it."""
    month = date.fromisoformat(f"{chart.month}-01")
    documents = f"{chart.documents} document{'s' if chart.documents != 1 else ''}"
    return cost_chart(
        chart.models,
        unit="questions",
        x_label=f"Cost per 1,000 questions, at API list prices of {month:%B %Y}",
        y_label=f"Score on {chart.questions} questions from {documents}",
        source=source,
    )
