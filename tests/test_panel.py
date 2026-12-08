from dataclasses import replace
from pathlib import Path

import pytest
from stand_ins import OPEN_MODEL

from shannon_game import panel


def test_the_best_open_model_has_the_top_score_on_everything_is_tokens(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    panel.OPEN_SCORES.parent.mkdir(parents=True)
    panel.OPEN_SCORES.write_text("model,score,size_gb\ntiny,0.2,1.0\nbig,0.8711106391099773,60.0\n")
    scores = panel.open_scores()
    assert scores == {"tiny": 0.2, "big": 0.8711106391099773}  # exact: rounding could tie two models
    big = replace(OPEN_MODEL, name="big")
    assert panel.best([OPEN_MODEL, big], scores) is big
