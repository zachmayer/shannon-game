from dataclasses import replace
from pathlib import Path

import pytest
from stand_ins import OPEN_MODEL

from shannon_game import panel


def test_the_best_open_model_has_the_top_score_on_everything_is_tokens(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    big = replace(OPEN_MODEL, name="big")
    monkeypatch.setattr(panel, "open_models", lambda: [OPEN_MODEL, big])
    panel.OPEN_SCORES.parent.mkdir(parents=True)
    panel.OPEN_SCORES.write_text("model,score,size_gb\ntiny,0.8711106,1.0\nbig,0.8711107,60.0\n")
    assert panel.best_open_model() is big
