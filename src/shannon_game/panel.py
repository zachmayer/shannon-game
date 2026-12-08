"""The open models of everything-is-tokens (the submodule), and the documents it scored them on. The panel
is the ones whose loss says how hard a word is."""

import csv
import functools
from pathlib import Path

from everything_is_tokens import inputs
from huggingface_hub import hf_hub_download
from huggingface_hub.errors import RemoteEntryNotFoundError
from tokenizers import Tokenizer

EIT = Path("everything-is-tokens")  # the submodule: the documents, the models and how they were scored
DOCUMENTS = EIT / "inputs/documents"
MODELS = EIT / "inputs/models.toml"
# The submodule's own score cache, which its `make all` fills. It isn't in git, so a machine that already
# has the scores elsewhere passes that folder instead.
SCORES = EIT / "outputs/scores"
OPEN_SCORES = EIT / "outputs/results/models.csv"  # each open model's score on everything-is-tokens


def panel() -> list[inputs.Model]:
    """The open models whose tokens can be placed in the text on this machine: those whose repo has a
    tokenizer.json, which loads without running the repo's own code. The rest need the model's Python."""
    return [model for model in inputs.parse_models(MODELS.read_text()) if has_tokenizer_json(model)]


def open_scores() -> dict[str, float]:
    """Each open model's score on everything-is-tokens, from the submodule's committed results."""
    with OPEN_SCORES.open(newline="") as handle:
        return {row["model"]: float(row["score"]) for row in csv.DictReader(handle)}


def best(models: list[inputs.Model], scores: dict[str, float]) -> inputs.Model:
    """The month's best open model: the one with the top score on everything-is-tokens."""
    return max(models, key=lambda model: scores[model.name])


def has_tokenizer_json(model: inputs.Model) -> bool:
    try:
        tokenizer(model.hf, model.revision)
    except RemoteEntryNotFoundError:  # Hugging Face answered: this revision has no such file
        return False
    return True


@functools.cache
def tokenizer(hf: str, revision: str) -> Tokenizer:
    """The model's tokenizer as everything-is-tokens ran it: the whole text, no special tokens added, and
    a special token's name written in the text read as plain text."""
    loaded = Tokenizer.from_file(hf_hub_download(hf, "tokenizer.json", revision=revision))
    loaded.no_padding()
    loaded.no_truncation()
    loaded.encode_special_tokens = True
    return loaded
