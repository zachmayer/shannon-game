"""The panel: the closed models a customer's chart compares, from the month's results. It is every model in
them but the old flagships, those that are off the frontier, dear, and replaced: a newer model of their own
lab scores higher for at most a tenth more. Nor a model its lab has shut down, which no run could ask."""

import pandas as pd

from shannon_game import closed
from shannon_game.chart import contenders
from shannon_game.closed import ClosedModel
from shannon_game.report import CLOSED_SCORES

# The month whose results and list prices the panel comes from. Change it with each month's report: a test
# checks it against the documents' month.
MONTH = "2026-11"
QUESTIONS = 200  # in a customer's run
DEAR = 1.0  # dollars, for a run of QUESTIONS questions
MORE = 1.1  # the most a replacement may cost, as a multiple of what it replaces
# Shut down on 2026-12-11, by https://developers.openai.com/api/docs/deprecations. GPT-4o, GPT-4o mini,
# GPT-4.1 and GPT-4.1 mini follow on 2027-01-14: they go a week before, since a payment reruns for a week.
RETIRED = {"gpt-5", "gpt-5-mini", "gpt-5-nano"}


def old_flagships(table: pd.DataFrame) -> list[str]:
    """The models of models.csv's table that drop out: off the frontier, dear, and replaced."""
    run = table["usd"] / table["questions"] * QUESTIONS
    off = set(table.index) - set(contenders(table))
    return [
        name
        for name in table.index
        if name in off
        and run[name] > DEAR
        and any(
            table.at[other, "lab"] == table.at[name, "lab"]
            and table.at[other, "released"] > table.at[name, "released"]
            and table.at[other, "score"] > table.at[name, "score"]
            and run[other] <= MORE * run[name]
            for other in table.index
        )
    ]


def models() -> list[ClosedModel]:
    """The panel, best score first, with each model's list prices."""
    table = pd.read_csv(CLOSED_SCORES, index_col="model")
    by_name = {model.name: model for model in closed.read()}
    dropped = set(old_flagships(table)) | RETIRED
    return [by_name[name] for name in table.index if name not in dropped]
