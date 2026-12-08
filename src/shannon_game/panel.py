"""The panel: the open models of everything-is-tokens (the submodule), and their loss on every word of
every document. That benchmark saved each model's loss on each of its own tokens; here each model's
tokenizer says where its tokens fall, and words.py shares the losses out over the words. One file per
document in outputs/words/, kept until the document, the models or the scoring change."""

import csv
import functools
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from everything_is_tokens import inputs
from everything_is_tokens.score import SCORING
from huggingface_hub import hf_hub_download
from huggingface_hub.errors import RemoteEntryNotFoundError
from tokenizers import Tokenizer

from shannon_game import words

EIT = Path("everything-is-tokens")  # the submodule: the documents, the models and how they were scored
DOCUMENTS = EIT / "inputs/documents"
MODELS = EIT / "inputs/models.toml"
# The submodule's own score cache, which its `make all` fills. It isn't in git, so a machine that already
# has the scores elsewhere passes that folder instead.
SCORES = EIT / "outputs/scores"
OPEN_SCORES = EIT / "outputs/results/models.csv"  # each open model's score on everything-is-tokens
WORDS = Path("outputs/words")
WORDS_VERSION = 2  # bump when a change here or in words.py alters a word's loss, so every file is redone


@dataclass(frozen=True)
class WordLosses:
    """A document's words and each panel model's loss on each, in nats."""

    words: list[words.Word]
    models: list[str]  # the panel models' short names: the rows of loss
    loss: np.ndarray  # [model, word]: -ln p(the whitespace before the word, then the word | the text before)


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


def token_losses(scores: Path, document: inputs.Document, model: inputs.Model) -> np.ndarray:
    """The model's loss on each of its tokens of the document, in nats, from everything-is-tokens' cache.
    The score must be of this exact text, by this exact model, under the submodule's scoring."""
    path = scores / document.doc_id / f"{model.name}.json"
    if not path.exists():
        msg = f"No score at {path}. Score the pair in everything-is-tokens, or pass the folder that has it."
        raise FileNotFoundError(msg)
    record = json.loads(path.read_text())
    current = (document.sha256, model.spec, SCORING)
    if (record["text_sha256"], record["model_config"], record["scoring"]) != current:
        msg = f"{path} scores another text, model revision or scorer than the submodule's: rescore it there"
        raise ValueError(msg)
    return -np.array(record["logprob"], dtype=np.float64)


def word_losses(scores: Path, document: inputs.Document, models: list[inputs.Model]) -> WordLosses:
    """Each model's loss on each of the document's words."""
    found = words.split(document.text)
    starts = np.array([word.start for word in found])
    stops = np.array([word.end for word in found])
    loss = np.empty((len(models), len(found)), dtype=np.float32)
    for row, model in enumerate(models):
        losses = token_losses(scores, document, model)
        encoding = tokenizer(model.hf, model.revision).encode(document.text, add_special_tokens=False)
        if len(encoding.ids) != len(losses):
            msg = (
                f"{model.name} splits {document.doc_id} into {len(encoding.ids)} tokens here, but was scored "
                f"on {len(losses)}: its tokenizer.json isn't the tokenizer it was scored with"
            )
            raise ValueError(msg)
        ends = words.token_ends(encoding.offsets, document.text)
        loss[row] = words.loss_between(ends, losses, starts, stops)
    return WordLosses(found, [model.name for model in models], loss)


def key(document: inputs.Document, models: list[inputs.Model]) -> str:
    """Everything that decides a document's file in outputs/words/, hashed."""
    parts = [WORDS_VERSION, SCORING, document.sha256, [[model.name, model.spec] for model in models]]
    return hashlib.sha256(json.dumps(parts).encode()).hexdigest()


def load(document: inputs.Document, models: list[inputs.Model]) -> WordLosses | None:
    """The document's saved word losses, or None if there are none for this text and these models."""
    path = WORDS / f"{document.doc_id}.npz"
    if not path.exists():
        return None
    with np.load(path) as saved:
        if str(saved["key"]) != key(document, models):
            return None
        spans = zip(saved["start"].tolist(), saved["first"].tolist(), saved["end"].tolist(), strict=True)
        return WordLosses([words.Word(*span) for span in spans], saved["models"].tolist(), saved["loss"])


def save(document: inputs.Document, models: list[inputs.Model], losses: WordLosses) -> None:
    """One document's file, written whole or not at all."""
    WORDS.mkdir(parents=True, exist_ok=True)
    partial = WORDS / f"{document.doc_id}.partial.npz"
    np.savez_compressed(
        partial,
        key=key(document, models),
        models=np.array(losses.models),
        start=np.array([word.start for word in losses.words]),
        first=np.array([word.first for word in losses.words]),
        end=np.array([word.end for word in losses.words]),
        loss=losses.loss,
    )
    partial.replace(WORDS / f"{document.doc_id}.npz")
