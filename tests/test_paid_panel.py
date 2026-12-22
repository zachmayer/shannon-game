import pandas as pd

from shannon_game import closed, month
from shannon_game.paid import panel
from shannon_game.report import CLOSED_SCORES

# Those the rule drops from November's results: each lab's dear old flagships, which a newer model beats
# for at most a tenth more.
DROPPED = {
    "claude-fable-5",
    "claude-fable-5-1",
    "claude-opus-4-5",
    "claude-opus-4-6",
    "claude-opus-4-7",
    "claude-opus-4-8",
    "claude-opus-5",
    "claude-opus-5-5",
    "gpt-6-astra",
    "gpt-5.5",
    "gpt-5.6-sol",
    "o3",
}

PANEL = 33  # the models a buyer is told of


def test_the_panel_is_every_model_of_the_months_results_but_its_old_flagships() -> None:
    table = pd.read_csv(CLOSED_SCORES, index_col="model")
    assert set(panel.old_flagships(table)) == DROPPED
    left_out = panel.RETIRED | {panel.ALIAS}
    assert set(table.index) - DROPPED >= left_out  # else it names a model the panel has lost anyway
    kept = [name for name in table.index if name not in DROPPED | left_out]
    assert [model.name for model in panel.models()] == kept
    assert len(kept) == PANEL


def test_the_panel_is_the_month_of_the_documents_it_was_scored_on() -> None:
    assert f"{closed.month_began(month.documents().values()):%Y-%m}" == panel.MONTH
