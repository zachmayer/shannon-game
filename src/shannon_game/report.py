"""Report: how each closed model ranked each question's candidates, from its cached answers. In git:
outputs/results/ranks.csv, one row per model and question, from which any measure can be made again;
outputs/results/models.csv, one row per model; and the README's table of the Pareto frontier, and its
ranking with a chart of score against cost. A question that any model refused is dropped for them all. A
model is reported once it has answered every other question: models are compared on the same ones. Its
answers to the no-passage control are reported beside them, and never scored with them."""

import csv
from dataclasses import astuple, dataclass, fields
from pathlib import Path

import pandas as pd

from shannon_game import closed, score
from shannon_game.answers import cache, control, control_questions
from shannon_game.chart import cost_chart, opus_chart, pareto
from shannon_game.closed import ClosedModel, Usage
from shannon_game.month import Document
from shannon_game.questions import Question

RANKS = Path("outputs/results/ranks.csv")
CLOSED_SCORES = Path("outputs/results/models.csv")
README = Path("README.md")
CHART = Path("docs/charts/all.svg")
OPUS_CHART = Path("docs/charts/opus.svg")  # in the README, outside its blocks
OPUS = "claude-opus-"
# Where the chart opens on its own, so a browser names the model under the pointer.
CHART_URL = "https://github.com/zachmayer/shannon-game/raw/main/docs/charts/all.svg"
# The README's blocks: each goes between markers of its name, <!-- results:start --> and <!-- results:end -->.
RESULTS, FRONTIER = "results", "frontier"
SHOWN, HIDDEN = "shown", "hidden"  # ranks.csv's passage column: whether the model read it
TOKENS = [field.name for field in fields(Usage)]
RANK_COLUMNS = ["model", "doc_id", "cut", "passage", "ranks", "requests", *TOKENS, "usd"]
MODEL_COLUMNS = [
    "questions",
    "unranked",
    "refused",
    "score",
    "low",
    "high",
    "thought",
    "no_passage",
    "usd",
    "usd_per_1000",
    "lab",
    "released",
    "cutoff",
]
NOT_YET = "No closed model has answered every question yet."
ONE_PERCENT = 0.01
THOUGHT_NOTE = (
    "Some models thought some of the time, despite being asked not to. I scored those answers like the rest."
)
NO_ANSWER_NOTE = (
    "No answer is how often a model ran out of output or never gave a full ranking. Each of those scores 0, "
    "so a high share pulls its score down."
)
# The README's mark on a model released once the documents' month had begun, and what it means.
LATE = "\\*"
LATE_NOTE = (
    f"Some models (marked with a {LATE}) came out after the month began, but I included them "
    "because their labs say their training data ends before the first post."
)
SUPPOSED = "†"  # and on one let in by Zach's guess at its cutoff
SUPPOSED_NOTE = (
    f"The labs of the models marked with a {SUPPOSED} don't say when their training data ends. I included "
    "them because I think it ends before the first post, but they may have read some of the posts."
)


@dataclass(frozen=True)
class Rank:
    """One model's answer to one question, as ranks.csv keeps it."""

    model: str
    doc_id: str
    cut: int
    shown: bool  # whether the model read the passage: False for the no-passage control
    ranks: tuple[int, ...] | None  # each candidate's, in the official order: None if it gave no ranking
    requests: int
    usage: Usage
    usd: float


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
            score.ranks(question, answer.ranking),
            answer.requests,
            answer.usage,
            model.usd(answer.usage),
        )
        for question, answer in answers.items()
    ]


def opus_table(
    opuses: list[ClosedModel], documents: dict[str, Document], questions: list[Question]
) -> pd.DataFrame:
    """The Opus chart's rows, each Claude Opus that answered them all, one left out of the ranking included:
    on the questions that no Opus refused, so they are compared on the same ones, though fewer than the
    ranking's."""
    common = cache.unrefused(opuses, documents, questions)
    answers = [ranks(model, documents, common, shown=True) for model in opuses]
    rows = [row for answered in answers if len(answered) == len(common) for row in answered]
    return model_table(rows, [], opuses, {model.name: 0 for model in opuses}) if rows else pd.DataFrame()


def write_ranks(rows: list[Rank]) -> None:
    """outputs/results/ranks.csv: ranks is empty where a model gave no ranking, and usd is exact."""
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
                    "" if row.ranks is None else " ".join(map(str, row.ranks)),
                    row.requests,
                    *astuple(row.usage),
                    repr(row.usd),
                ]
            )


def scored(rows: list[Rank]) -> pd.DataFrame:
    """One row per answer: its model, document, score and cost, whether it has no ranking, and whether the
    model thought before it."""
    return pd.DataFrame(
        {
            "model": [row.model for row in rows],
            "doc_id": [row.doc_id for row in rows],
            "score": [score.score(row.ranks) for row in rows],
            "unranked": [row.ranks is None for row in rows],
            "thought": [row.usage.reasoning_tokens > 0 for row in rows],
            "usd": [row.usd for row in rows],
        }
    )


def document_scores(rows: list[Rank]) -> pd.DataFrame:
    """Each model's mean score on each document: a row a document, a column a model."""
    return scored(rows).groupby(["doc_id", "model"])["score"].mean().unstack()


def question_counts(rows: list[Rank]) -> pd.Series:
    """How many questions each document has, in document_scores' order."""
    return scored(rows).groupby(["doc_id", "model"]).size().unstack().iloc[:, 0]


def model_table(
    rows: list[Rank], hidden_rows: list[Rank], models: list[ClosedModel], refused: dict[str, int]
) -> pd.DataFrame:
    """models.csv: a row per model, best score first, from its answers with the passage (rows) and to the
    control (hidden_rows), if it was asked. refused counts the questions each model refused, which the rows
    leave out. METHOD_DETAILS.md says what each column is."""
    by_model = scored(rows).groupby("model", sort=False)
    table = pd.DataFrame(
        {
            "questions": by_model.size(),
            "unranked": by_model["unranked"].sum(),
            "score": by_model["score"].mean(),
            "thought": by_model["thought"].mean(),
            "usd": by_model["usd"].sum(),
            "usd_per_1000": 1000 * by_model["usd"].sum() / by_model["doc_id"].nunique(),
        }
    )
    by_document = document_scores(rows)[table.index]
    table["low"], table["high"] = score.intervals(by_document.to_numpy(), question_counts(rows).to_numpy())
    table["no_passage"] = scored(hidden_rows).groupby("model")["score"].mean()
    table["refused"] = [refused[name] for name in table.index]
    by_name = {model.name: model for model in models}
    table["lab"] = [by_name[name].lab for name in table.index]
    table["released"] = [by_name[name].released.isoformat() for name in table.index]
    cutoffs = [by_name[name].cutoff for name in table.index]
    table["cutoff"] = ["" if day is None else day.isoformat() for day in cutoffs]
    return table.sort_values("score", ascending=False, kind="stable")[MODEL_COLUMNS]


def shares(column: pd.Series) -> list[str]:
    """Each share as a percentage: <1% where it would round to none, or nearly."""
    return ["<1%" if 0 < share < ONE_PERCENT else f"{share:.0%}" for share in column]


def ranking(table: pd.DataFrame, marks: dict[str, str]) -> str:
    """The README's ranking, with the marked models' release dates followed by their marks."""
    released = [f"{day}{marks.get(name, '')}" for name, day in table["released"].items()]
    shown = pd.DataFrame(
        {
            "Rank": range(1, len(table) + 1),
            "Model": table.index,
            "Score": table["score"].map("{:.3f}".format).to_numpy(),
            "No answer": shares(table["unranked"] / table["questions"]),
            "Thought": shares(table["thought"]),
            "Cost per 1,000 documents": table["usd_per_1000"].map("${:,.2f}".format).to_numpy(),
            "Lab": table["lab"].to_numpy(),
            "Released": released,
        }
    )
    aligned = ("right", "left", "right", "right", "right", "right", "left", "left")
    return shown.to_markdown(index=False, colalign=aligned, disable_numparse=True)


def frontier(table: pd.DataFrame) -> str:
    """The README's short table: the models on the Pareto frontier, best score first."""
    points = dict(zip(table.index, zip(table["usd_per_1000"], table["score"], strict=True), strict=True))
    best = table.loc[pareto(points)[::-1]]
    shown = pd.DataFrame(
        {
            "Model": best.index,
            "Score": best["score"].map("{:.3f}".format).to_numpy(),
            "Cost per 1,000 documents": best["usd_per_1000"].map("${:,.2f}".format).to_numpy(),
        }
    )
    return shown.to_markdown(index=False, colalign=("left", "right", "right"), disable_numparse=True)


def swap_gap(rows: list[Rank], order: list[str]) -> float:
    """How close in score two models must be for another month's documents to plausibly swap them: twice the
    standard error of the gap between neighbours in the ranking, the median over the neighbouring pairs.
    order is the models, best first."""
    counts = question_counts(rows)
    gaps = document_scores(rows)[order].diff(axis=1)
    off = gaps - gaps.mul(counts, axis=0).sum() / counts.sum()  # how far each document's gap is from the gap
    return float(2 * off.mul(counts / counts.mean(), axis=0).sem().median())


def block(
    rows: list[Rank], table: pd.DataFrame, marks: dict[str, str], dropped: int, left_out: list[ClosedModel]
) -> str:
    """The README's results: the ranking, its notes and the chart. dropped is how many questions were."""
    parts = [ranking(table, marks), THOUGHT_NOTE]
    if len(table) > 1 and len({row.doc_id for row in rows}) > 1:
        gap = swap_gap(rows, list(table.index))
        parts[-1] += f" The ranking is noisy: models within about {gap:.1g} of each other could swap."
    if table["unranked"].any():
        parts.append(NO_ANSWER_NOTE)
    if dropped:
        parts.append(
            f"I dropped {dropped:,} questions for every model, because a safety filter refused to let at "
            "least one model answer them."
        )
    parts += [f"I left out {model.name}: {model.left_out}." for model in left_out]
    used = {marks.get(name) for name in table.index}
    parts += [note for mark, note in ((LATE, LATE_NOTE), (SUPPOSED, SUPPOSED_NOTE)) if mark in used]
    alt = "Score against cost per 1,000 documents, with the Pareto frontier and the labs marked"
    parts.append(f"[![{alt}]({CHART})]({CHART_URL})")
    parts.append("Open the chart and hover over a point to see which model it is.")
    return "\n\n".join(parts)


def with_block(readme: str, name: str, text: str) -> str:
    """The README with the text between its markers of that name replaced."""
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    before, rest = readme.split(start)
    _, after = rest.split(end)
    return f"{before}{start}\n{text}\n{end}{after}"


def report(
    models: list[ClosedModel], documents: dict[str, Document], questions: list[Question]
) -> pd.DataFrame | None:
    """Write ranks.csv, models.csv, the README's blocks and its chart. Returns models.csv's table: None if
    no model has answered every question yet."""
    opuses = [model for model in models if model.name.startswith(OPUS)]
    left_out = [model for model in models if model.left_out]
    models = [model for model in models if not model.left_out]
    scored_questions = cache.unrefused(models, documents, questions)
    hidden_questions = [question for question in control_questions(questions) if question in scored_questions]
    hidden_questions = cache.unrefused(map(control, models), documents, hidden_questions)
    refused = {model.name: len(cache.refused(model, documents, questions)) for model in models}
    rows: list[Rank] = []
    hidden_rows: list[Rank] = []
    for model in models:
        answers = ranks(model, documents, scored_questions, shown=True)
        hidden_answers = ranks(model, documents, hidden_questions, shown=False)
        if len(answers) == len(scored_questions):
            rows += answers
            if len(hidden_answers) == len(hidden_questions):
                hidden_rows += hidden_answers
    write_ranks(rows + hidden_rows)
    readme = README.read_text(encoding="utf-8")
    if not rows:
        CLOSED_SCORES.write_text(",".join(["model", *MODEL_COLUMNS]) + "\n")
        for name in (FRONTIER, RESULTS):
            readme = with_block(readme, name, NOT_YET)
        README.write_text(readme, encoding="utf-8")
        return None
    table = model_table(rows, hidden_rows, models, refused)
    table.to_csv(CLOSED_SCORES, index_label="model", lineterminator="\n")
    began = closed.month_began(documents.values())
    marks = {m.name: SUPPOSED if m.supposed_cutoff else LATE for m in models if m.released >= began}
    readme = with_block(readme, FRONTIER, frontier(table))
    readme = with_block(
        readme, RESULTS, block(rows, table, marks, len(questions) - len(scored_questions), left_out)
    )
    README.write_text(readme, encoding="utf-8")
    CHART.parent.mkdir(parents=True, exist_ok=True)
    chart = cost_chart(
        table,
        unit="documents",
        x_label="Cost per 1,000 documents, at API list prices",
        y_label="Score",
        source=None,
    )
    CHART.write_text(chart, encoding="utf-8")
    opus = opus_table(opuses, documents, questions)
    if len(opus) > 1:
        OPUS_CHART.write_text(opus_chart(opus), encoding="utf-8")
    return table
