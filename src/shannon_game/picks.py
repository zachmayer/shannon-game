"""Picks: the words of each document the closed models are asked about. They are the document's hardest
words: the ones the open models lose the most bits on, none of them inside a link or a handle.
outputs/results/picked_words.csv lists them, in git."""

import csv
import math
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from everything_is_tokens import inputs

from shannon_game import panel, words
from shannon_game.words import Word

PICKED = Path("outputs/results/picked_words.csv")
COUNT = 20  # words asked per document: its hardest (Zach, 2026-12-08)
BEFORE = 60  # characters of the text before each word that the file shows, for a reader
LN2 = math.log(2)  # nats in a bit


@dataclass(frozen=True)
class Pick:
    doc_id: str
    rank: int  # 1 is the document's hardest word
    word: Word
    bits: float  # the panel's median loss on the word, in bits: how hard it is


def hardness(loss: np.ndarray) -> np.ndarray:
    """How hard each word is, from each panel model's loss on each word ([model, word]): its median loss
    across the models, in the loss's units."""
    return np.median(loss, axis=0)


def hardest(loss: np.ndarray, count: int) -> np.ndarray:
    """The count hardest words' indices, hardest first, from each panel model's loss on each word
    ([model, word]). Ties go to the earlier word."""
    return np.argsort(-hardness(loss), kind="stable")[:count]


def picked(loss: np.ndarray, played: np.ndarray) -> np.ndarray:
    """The picked words' indices, hardest first, from each panel model's loss on each word ([model,
    word]) and which words may be asked (played): the COUNT hardest of those."""
    askable = np.flatnonzero(played)
    return askable[hardest(loss[:, askable], COUNT)]


def write(documents: list[inputs.Document], models: list[inputs.Model]) -> None:
    """Every document's picks, from outputs/words/, to outputs/results/picked_words.csv, in the text's
    order. models are the panel's."""
    PICKED.parent.mkdir(parents=True, exist_ok=True)
    with PICKED.open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["doc_id", "rank", "start", "first", "end", "bits", "before", "word"])
        for document in documents:
            losses = panel.load(document, models)
            if losses is None:
                msg = f"No current outputs/words/ file for {document.doc_id}: run make words"
                raise ValueError(msg)
            data = document.text.encode("utf-8")
            chosen = picked(losses.loss, ~words.left_out(document.text, losses.words))
            bits = hardness(losses.loss) / LN2
            rank = {int(index): place for place, index in enumerate(chosen, start=1)}
            for index in sorted(rank):
                word = losses.words[index]
                before = " ".join(data[: word.first].decode("utf-8")[-BEFORE:].split())
                text = data[word.first : word.end].decode("utf-8")
                writer.writerow(
                    [
                        document.doc_id,
                        rank[index],
                        word.start,
                        word.first,
                        word.end,
                        f"{bits[index]:.3f}",
                        before,
                        text,
                    ]
                )


def read() -> list[Pick]:
    """outputs/results/picked_words.csv, in its order: by document, in the text's order."""
    with PICKED.open(newline="") as handle:
        return [
            Pick(
                row["doc_id"],
                int(row["rank"]),
                Word(int(row["start"]), int(row["first"]), int(row["end"])),
                float(row["bits"]),
            )
            for row in csv.DictReader(handle)
        ]
