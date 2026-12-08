"""What a month starts from, all of it in everything-is-tokens (the submodule): the documents, and the open
model that predicts them best."""

import csv
import functools
import re
from dataclasses import replace
from pathlib import Path

from everything_is_tokens import inputs
from huggingface_hub import hf_hub_download
from tokenizers import Tokenizer

EIT = Path("everything-is-tokens")
DOCUMENTS = EIT / "inputs/documents"
OPEN_MODELS = EIT / "inputs/models.toml"
OPEN_SCORES = EIT / "outputs/results/models.csv"
# A Markdown link, [text](address). The address may hold one pair of parentheses of its own. The text may hold
# one pair of square brackets, and never a blank line. An autolink, <address>, is all address.
ADDRESS = r"(?:[^()\s\\]|\\.|\([^()\s]*\))+"
LINK = re.compile(rf"\[((?:[^\[\]\\\n]|\n(?!\n)|\\.|\[[^\[\]\n]*\])*)\]\({ADDRESS}\)")
AUTOLINK = re.compile(r"<https?://[^<>\s]+>")


def documents() -> dict[str, inputs.Document]:
    """The month's documents as the game plays them, without their links, by doc_id."""
    return {
        document.doc_id: replace(document, text=without_links(document.text))
        for document in inputs.read_documents(DOCUMENTS)
    }


def without_links(text: str) -> str:
    """The text with each link's own text kept, and its address and brackets gone."""
    return AUTOLINK.sub("", LINK.sub(r"\1", text))


def open_models() -> list[inputs.Model]:
    return inputs.parse_models(OPEN_MODELS.read_text())


def best_open_model() -> inputs.Model:
    """The month's best open model: the one with the top score on everything-is-tokens."""
    with OPEN_SCORES.open(newline="") as handle:
        scores = {row["model"]: float(row["score"]) for row in csv.DictReader(handle)}
    return max(open_models(), key=lambda model: scores[model.name])


@functools.cache
def tokenizer(hf: str, revision: str) -> Tokenizer:
    """The model's tokenizer as everything-is-tokens ran it: the whole text, no special tokens added, and
    a special token's name written in the text read as plain text."""
    loaded = Tokenizer.from_file(hf_hub_download(hf, "tokenizer.json", revision=revision))
    loaded.no_padding()
    loaded.no_truncation()
    loaded.encode_special_tokens = True
    return loaded
