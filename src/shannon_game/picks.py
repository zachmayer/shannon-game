"""Picks: the words of each document the closed models are asked about, none of them inside a link or a
handle. A document's hardest words are set aside, and its picks are the words left that tell the open
models apart: where the worse-scoring half of the panel loses most to the better half.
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
SET_ASIDE = 10  # a document's hardest words, which are never asked
COUNT = 10  # words asked per document
BEFORE = 60  # characters of the text before each word that the file shows, for a reader
LN2 = math.log(2)  # nats in a bit


@dataclass(frozen=True)
class Pick:
    doc_id: str
    rank: int  # 1 is the document's widest gap
    word: Word
    better_bits: float  # the mean loss on the word of the better-scoring half of the panel, in bits
    worse_bits: float  # and of the worse-scoring half: the gap is this less that


def hardest(loss: np.ndarray, count: int) -> np.ndarray:
    """The count hardest words' indices, hardest first, from each panel model's loss on each word
    ([model, word]). A word is as hard as its median loss across the models; ties go to the earlier word."""
    return np.argsort(-np.median(loss, axis=0), kind="stable")[:count]


def best_first(names: list[str], scores: dict[str, float]) -> np.ndarray:
    """The models' rows, best score first; tied models stay in their order."""
    return np.array(sorted(range(len(names)), key=lambda row: -scores[names[row]]), dtype=np.intp)


def halves(loss: np.ndarray, rows: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Each word's mean loss in the better half of the models and in the worse half, in the loss's units.
    rows are the models' rows, best model first; of an odd number, the middle model is in the worse half."""
    better, worse = rows[: len(rows) // 2], rows[len(rows) // 2 :]
    return loss[better].mean(axis=0), loss[worse].mean(axis=0)


def picked(loss: np.ndarray, played: np.ndarray, rows: np.ndarray) -> np.ndarray:
    """The picked words' indices, widest gap first, from each panel model's loss on each word ([model,
    word]), which words may be asked (played) and the models' rows, best model first.

    The SET_ASIDE hardest of the words that may be asked are set aside: nearly every model fails on those,
    the best ones too, so they tell models apart least. Of the rest, the COUNT with the widest gap are
    picked: the worse half's mean loss less the better half's. Ties go to the earlier word."""
    askable = np.flatnonzero(played)
    free = np.setdiff1d(askable, askable[hardest(loss[:, askable], SET_ASIDE)])
    better, worse = halves(loss, rows)
    gap = (worse - better) / LN2
    return free[np.argsort(-gap[free], kind="stable")[:COUNT]]


def write(documents: list[inputs.Document], models: list[inputs.Model], scores: dict[str, float]) -> None:
    """Every document's picks, from outputs/words/, to outputs/results/picked_words.csv, in the text's
    order. models are the panel's and scores each one's score on everything-is-tokens."""
    rows = best_first([model.name for model in models], scores)
    PICKED.parent.mkdir(parents=True, exist_ok=True)
    with PICKED.open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(
            ["doc_id", "rank", "start", "first", "end", "better_bits", "worse_bits", "before", "word"]
        )
        for document in documents:
            losses = panel.load(document, models)
            if losses is None:
                msg = f"No current outputs/words/ file for {document.doc_id}: run make words"
                raise ValueError(msg)
            data = document.text.encode("utf-8")
            chosen = picked(losses.loss, ~words.left_out(document.text, losses.words), rows)
            better, worse = halves(losses.loss, rows)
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
                        f"{better[index] / LN2:.3f}",
                        f"{worse[index] / LN2:.3f}",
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
                float(row["better_bits"]),
                float(row["worse_bits"]),
            )
            for row in csv.DictReader(handle)
        ]
