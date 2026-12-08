"""Report: where each closed model ranked each question's real word, from its cached answers. In git:
outputs/results/ranks.csv, one row per model and question, from which any measure can be made again;
outputs/results/models.csv, one row per model; and the README's ranking with its chart of score against
cost. A model is reported once it has answered every question: models are compared on the same ones. Its
answers to the no-document control are reported beside them, and never scored with them."""

import csv
from dataclasses import astuple, dataclass, fields
from pathlib import Path
from statistics import fmean

import pandas as pd
from everything_is_tokens.inputs import Document
from everything_is_tokens.results import replace_table, swap_gap, swap_note

from shannon_game import closed, score
from shannon_game.answers import cache, control, control_questions
from shannon_game.chart import cost_chart
from shannon_game.closed import ClosedModel, Usage
from shannon_game.questions import Question

RANKS = Path("outputs/results/ranks.csv")
CLOSED_SCORES = Path("outputs/results/models.csv")
README = Path("README.md")
CHART = Path("docs/charts/all.svg")  # the README's: each model's score against its cost
# Where the chart opens on its own, so a browser names the model under the pointer.
CHART_URL = "https://github.com/zachmayer/shannon-game/raw/main/docs/charts/all.svg"
SHOWN, HIDDEN = "shown", "hidden"  # ranks.csv's document column: whether the model read the text
TOKENS = [field.name for field in fields(Usage)]
RANK_COLUMNS = ["model", "doc_id", "cut", "document", "candidates", "place", "requests", *TOKENS, "usd"]
MODEL_COLUMNS = [
    "questions",
    "unranked",
    *score.MEASURES,
    "no_document",
    "usd",
    "usd_per_1000",
    "lab",
    "released",
    "cutoff",
]
NOT_YET = "No closed model has answered every question yet."
# The README's mark on a model released once the documents' month had begun, and what it means.
LATE = "\\*"
LATE_NOTE = (
    f"{LATE} Released after the month's first post was published. It takes part because its lab says "
    "its training data ends before the month began."
)


@dataclass(frozen=True)
class Rank:
    """One model's answer to one question, as ranks.csv keeps it."""

    model: str
    doc_id: str
    cut: int
    shown: bool  # whether the model read the text: False for the no-document control
    candidates: int  # how many the question shows
    place: int | None  # the real word's place in the model's ranking, 1 first: None if it gave no ranking
    requests: int  # API calls: more than one when the model was asked again
    usage: Usage
    usd: float  # what the answer cost at list prices


def ranks(
    model: ClosedModel, documents: dict[str, Document], questions: list[Question], *, shown: bool
) -> list[Rank]:
    """The model's answers to the questions: fewer than the questions if it hasn't answered them all."""
    answers = cache.cached(model if shown else control(model), documents, questions)
    return [
        Rank(
            model.name,
            question.doc_id,
            question.cut,
            shown,
            len(question.candidates),
            score.place(question, answer.ranking),
            answer.requests,
            answer.usage,
            model.usd(answer.usage),
        )
        for question, answer in answers.items()
    ]


def write_ranks(rows: list[Rank]) -> None:
    """outputs/results/ranks.csv: place is empty where a model gave no ranking, and usd is exact."""
    RANKS.parent.mkdir(parents=True, exist_ok=True)
    with RANKS.open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(RANK_COLUMNS)
        for row in rows:
            writer.writerow(
                [
                    row.model,
                    row.doc_id,
                    row.cut,
                    SHOWN if row.shown else HIDDEN,
                    row.candidates,
                    "" if row.place is None else row.place,
                    row.requests,
                    *astuple(row.usage),
                    repr(row.usd),
                ]
            )


def measures(rows: list[Rank]) -> pd.DataFrame:
    """One row per answer: its model, document and cost, whether it has no ranking, and its value on each
    of score.MEASURES."""
    return pd.DataFrame(
        {
            "model": [row.model for row in rows],
            "doc_id": [row.doc_id for row in rows],
            "unranked": [row.place is None for row in rows],
            "usd": [row.usd for row in rows],
            **{
                name: [score.value(name, row.place, row.candidates) for row in rows]
                for name in score.MEASURES
            },
        }
    )


def model_table(rows: list[Rank], hidden_rows: list[Rank], models: list[ClosedModel]) -> pd.DataFrame:
    """One row per model, best headline score first, from its answers with the text (rows): its questions,
    how many it gave no ranking for, its mean on each measure, what those answers cost at list prices,
    that cost per 1,000 documents (over the documents it was asked about, times 1,000), its lab, its
    release date, and the training cutoff inputs/models.toml records for it, if any. no_document is its
    headline score on the control's answers: empty if it wasn't asked."""
    by_model = measures(rows).groupby("model", sort=False)
    table = pd.DataFrame(
        {
            "questions": by_model.size(),
            "unranked": by_model["unranked"].sum(),
            **{name: by_model[name].mean() for name in score.MEASURES},
            "usd": by_model["usd"].sum(),
            "usd_per_1000": 1000 * by_model["usd"].sum() / by_model["doc_id"].nunique(),
        }
    )
    table["no_document"] = measures(hidden_rows).groupby("model")[score.HEADLINE].mean()
    by_name = {model.name: model for model in models}
    table["lab"] = [by_name[name].lab for name in table.index]
    table["released"] = [by_name[name].released.isoformat() for name in table.index]
    cutoffs = [by_name[name].cutoff for name in table.index]
    table["cutoff"] = ["" if day is None else day.isoformat() for day in cutoffs]
    return table.sort_values(score.HEADLINE, ascending=False, kind="stable")[MODEL_COLUMNS]


def ranking(table: pd.DataFrame, late: frozenset[str] = frozenset()) -> str:
    """The README's ranking, best first, as a Markdown table. The release date of each model named in
    late carries the mark LATE."""
    released = [f"{day}{LATE}" if name in late else day for name, day in table["released"].items()]
    shown = pd.DataFrame(
        {
            "Rank": range(1, len(table) + 1),
            "Model": table.index,
            "Score": table[score.HEADLINE].map("{:.3f}".format).to_numpy(),
            "Cost per 1,000 documents": table["usd_per_1000"].map("${:,.2f}".format).to_numpy(),
            "Lab": table["lab"].to_numpy(),
            "Released": released,
        }
    )
    aligned = ("right", "left", "right", "right", "left", "left")
    return shown.to_markdown(index=False, colalign=aligned, disable_numparse=True)


def chance(questions: list[Question]) -> float:
    """What a random ranking scores on the headline measure over the questions: each question's own
    chance, by how many candidates it shows."""
    return fmean(score.chance(score.HEADLINE, len(question.candidates)) for question in questions)


def swap(rows: list[Rank], order: list[str]) -> float:
    """everything-is-tokens' swap gap for the headline score: how close two models must be for another
    month's documents to plausibly swap them. That function reads a score that is a ratio of totals over
    documents, a model's loss over the baseline's. A mean over questions is such a ratio, the answers'
    values over their number: so a document's bytes are its questions, its cross-entropy the model's mean
    value on them, and its baseline 1."""
    by_document = measures(rows).groupby(["doc_id", "model"], sort=False)[score.HEADLINE]
    pairs = pd.DataFrame(
        {"cross_entropy": by_document.mean(), "bytes": by_document.size(), "baseline": 1.0}
    ).reset_index()
    return swap_gap(pairs, order)


def block(
    rows: list[Rank], table: pd.DataFrame, questions: list[Question], late: frozenset[str] = frozenset()
) -> str:
    """What goes between the README's results markers: the ranking, what a random ranking scores, the
    swap note where there are models and documents to make one from, what the mark on a late model's
    release date means if the ranking has one, and the chart."""
    note = f"Ranking the candidates at random scores {chance(questions):.3f}."
    if len(table) > 1 and len({row.doc_id for row in rows}) > 1:
        note += f" {swap_note(swap(rows, list(table.index)))}"
    if late & set(table.index):
        note += f"\n\n{LATE_NOTE}"
    alt = "Score against cost per 1,000 documents, with the Pareto frontier and the three labs marked"
    return (
        f"{ranking(table, late)}\n\n{note}\n\n[![{alt}]({CHART})]({CHART_URL})\n\n"
        "Open the chart and hover over a point to see which model it is."
    )


def report(
    models: list[ClosedModel], documents: dict[str, Document], questions: list[Question]
) -> pd.DataFrame | None:
    """Write ranks.csv, models.csv, the README's results and its chart, from the models that have answered
    every question, and return models.csv's table: None, and files that say so, if no model has yet. A
    reported model's control answers are kept too, once it has answered every control question."""
    hidden_questions = control_questions(questions)
    rows: list[Rank] = []
    hidden_rows: list[Rank] = []
    for model in models:
        answers = ranks(model, documents, questions, shown=True)
        hidden_answers = ranks(model, documents, hidden_questions, shown=False)
        if len(answers) == len(questions):
            rows += answers
            if len(hidden_answers) == len(hidden_questions):
                hidden_rows += hidden_answers
    write_ranks(rows + hidden_rows)
    readme = README.read_text(encoding="utf-8")
    if not rows:
        CLOSED_SCORES.write_text(",".join(["model", *MODEL_COLUMNS]) + "\n")
        README.write_text(replace_table(readme, NOT_YET), encoding="utf-8")
        return None
    table = model_table(rows, hidden_rows, models)
    table.to_csv(CLOSED_SCORES, index_label="model", lineterminator="\n")
    began = closed.month_began(documents.values())
    late = frozenset(model.name for model in models if model.released >= began)
    README.write_text(replace_table(readme, block(rows, table, questions, late)), encoding="utf-8")
    CHART.parent.mkdir(parents=True, exist_ok=True)
    cost_chart(table.assign(score=table[score.HEADLINE]), CHART, chance=chance(questions))
    return table
