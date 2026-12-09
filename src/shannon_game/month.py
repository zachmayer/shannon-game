"""What a month starts from: its documents, and the open model that writes their decoys."""

import functools
import hashlib
import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from huggingface_hub import hf_hub_download
from tokenizers import Tokenizer

DOCUMENTS = Path("inputs/documents")
# A Markdown link, [text](address). The address may hold one pair of parentheses of its own. The text may hold
# one pair of square brackets, and never a blank line. An autolink, <address>, is all address.
ADDRESS = r"(?:[^()\s\\]|\\.|\([^()\s]*\))+"
LINK = re.compile(rf"\[((?:[^\[\]\\\n]|\n(?!\n)|\\.|\[[^\[\]\n]*\])*)\]\({ADDRESS}\)")
AUTOLINK = re.compile(r"<https?://[^<>\s]+>")


@dataclass(frozen=True)
class Document:
    doc_id: str
    url: str
    published: datetime  # first, in UTC
    text: str  # as the game plays it: from the "# Title" line on, without its links

    @property
    def sha256(self) -> str:
        return hashlib.sha256(self.text.encode()).hexdigest()


@dataclass(frozen=True)
class OpenModel:
    name: str
    hf: str  # its Hugging Face repo
    revision: str  # the repo's commit
    gpu: str  # the one it runs on, as Modal names it
    start_token: str  # what it reads before a text


# The best open model on Everything is Tokens' November 2026 posts. The "!" lets Modal give it no other GPU.
GEMMA = OpenModel(
    "gemma-4-31b", "google/gemma-4-31B", "5bbc2fb1c1b2c611d06e3d9f23c170ba21659d89", "H100!", "<bos>"
)
# This branch's experiment: Qwen writes the decoys, at Gemma's places.
QWEN = OpenModel(
    "qwen4-35b-a3b",
    "Qwen/Qwen4-35B-A3B",
    "c93e56b88723044caa5fb44d752795e41f7a0cc8",
    "H200",
    "<|endoftext|>",
)
# Where a repo keeps its tokenizer, if not in tokenizer.json.
TOKENIZERS = {QWEN.hf: "tokenizer-compat/tokenizer.json"}


def documents() -> dict[str, Document]:
    """The month's documents, by doc_id."""
    return {path.stem: read_document(path) for path in sorted(DOCUMENTS.glob("*.md"))}


def read_document(path: Path) -> Document:
    """A document's file: "key: value" lines between --- lines, then its text."""
    _, front, text = path.read_text(encoding="utf-8").split("---\n", 2)
    about = dict(line.split(": ", 1) for line in front.splitlines())
    published = datetime.fromisoformat(about["published"])
    return Document(path.stem, about["url"], published, without_links(text.lstrip("\n")))


def without_links(text: str) -> str:
    """The text with each link's own text kept, and its address and brackets gone."""
    return AUTOLINK.sub("", LINK.sub(r"\1", text))


@functools.cache
def tokenizer(hf: str, revision: str) -> Tokenizer:
    """The model's tokenizer as its samples are drawn: the whole text, no special tokens added, and a special
    token's name written in the text read as plain text."""
    loaded = Tokenizer.from_file(hf_hub_download(hf, TOKENIZERS.get(hf, "tokenizer.json"), revision=revision))
    loaded.no_padding()
    loaded.no_truncation()
    loaded.encode_special_tokens = True
    return loaded
