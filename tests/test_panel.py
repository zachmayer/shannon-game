import json
from dataclasses import replace
from pathlib import Path

import pytest
from everything_is_tokens import inputs
from everything_is_tokens.score import SCORING
from tokenizers import Tokenizer, models, pre_tokenizers

from shannon_game import panel
from shannon_game.words import Word

DOCUMENT = inputs.Document("doc", "# T\nhi there")
MODEL = inputs.Model(
    name="tiny",
    hf="org/tiny",
    revision="0" * 40,
    gpu="H100!",
    start_token="<s>",
    trust_remote_code=False,
    base=True,
    gated=False,
    size_gb=1.0,
    precision="bfloat16",
    moe=False,
)


def whitespace_tokenizer(_hf: str, _revision: str) -> Tokenizer:
    """Splits "# T\\nhi there" into "#", "T", "hi" and "there", leaving the whitespace out of every offset."""
    tokenizer = Tokenizer(models.WordLevel({"#": 0, "T": 1, "hi": 2, "there": 3, "?": 4}, unk_token="?"))
    tokenizer.pre_tokenizer = pre_tokenizers.Whitespace()
    return tokenizer


def save_score(scores: Path, logprobs: list[float], **changed: str) -> None:
    record = {
        "text_sha256": DOCUMENT.sha256,
        "model_config": MODEL.spec,
        "scoring": SCORING,
        "logprob": logprobs,
    } | changed
    (scores / DOCUMENT.doc_id).mkdir(parents=True)
    (scores / DOCUMENT.doc_id / f"{MODEL.name}.json").write_text(json.dumps(record))


def test_each_word_gets_the_loss_of_its_tokens(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(panel, "tokenizer", whitespace_tokenizer)
    save_score(tmp_path, [-1.0, -2.0, -3.0, -4.0])
    losses = panel.word_losses(tmp_path, DOCUMENT, [MODEL])
    assert losses.words == [Word(1, 2, 3), Word(3, 4, 6), Word(6, 7, 12)]  # " T", "\nhi", " there"
    assert losses.models == ["tiny"]
    assert losses.loss.tolist() == [[2.0, 3.0, 4.0]]  # the "#" token's loss belongs to no word


def test_a_score_of_another_text_or_scorer_is_refused(tmp_path: Path) -> None:
    save_score(tmp_path, [-1.0], scoring="an older scorer")
    with pytest.raises(ValueError, match="rescore it there"):
        panel.token_losses(tmp_path, DOCUMENT, MODEL)


def test_a_missing_score_says_where_it_looked(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError, match=r"doc/tiny\.json"):
        panel.token_losses(tmp_path, DOCUMENT, MODEL)


def test_a_tokenizer_that_splits_the_text_differently_than_the_score_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(panel, "tokenizer", whitespace_tokenizer)
    save_score(tmp_path, [-1.0, -2.0])
    with pytest.raises(ValueError, match="4 tokens here, but was scored on 2"):
        panel.word_losses(tmp_path, DOCUMENT, [MODEL])


def test_saved_word_losses_load_until_the_models_change(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(panel, "tokenizer", whitespace_tokenizer)
    monkeypatch.chdir(tmp_path)
    save_score(tmp_path / "scores", [-1.0, -2.0, -3.0, -4.0])
    losses = panel.word_losses(tmp_path / "scores", DOCUMENT, [MODEL])
    assert panel.load(DOCUMENT, [MODEL]) is None
    panel.save(DOCUMENT, [MODEL], losses)
    loaded = panel.load(DOCUMENT, [MODEL])
    assert loaded is not None
    assert (loaded.words, loaded.models, loaded.loss.tolist()) == (
        losses.words,
        losses.models,
        losses.loss.tolist(),
    )
    assert panel.load(DOCUMENT, []) is None  # another panel: the file no longer answers for it


def test_the_best_open_model_has_the_top_score_on_everything_is_tokens(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    panel.OPEN_SCORES.parent.mkdir(parents=True)
    panel.OPEN_SCORES.write_text("model,score,size_gb\ntiny,0.2,1.0\nbig,0.8711106391099773,60.0\n")
    scores = panel.open_scores()
    assert scores == {"tiny": 0.2, "big": 0.8711106391099773}  # exact: rounding could tie two models
    big = replace(MODEL, name="big", hf="org/big")
    assert panel.best([MODEL, big], scores) is big
