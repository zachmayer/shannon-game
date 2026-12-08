"""Hard words: the words of each document the closed models are asked about, none of them inside a
link or a handle. outputs/results/hard_words.csv lists them, in git."""

import csv
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from everything_is_tokens import inputs

from shannon_game import panel, words
from shannon_game.words import Word

HARD_WORDS = Path("outputs/results/hard_words.csv")
COUNT = 10  # hard words per document
BEFORE = 60  # characters of the text before each word that the file shows, for a reader


@dataclass(frozen=True)
class HardWord:
    doc_id: str
    rank: int  # 1 is the document's hardest word
    word: Word
    median_loss: float  # the panel's median loss on the word, in nats


def hardest(loss: np.ndarray, count: int = COUNT) -> np.ndarray:
    """The count hardest words' indices, hardest first, from each panel model's loss on each word
    ([model, word]). A word is as hard as its median loss across the models; ties go to the earlier word."""
    return np.argsort(-np.median(loss, axis=0), kind="stable")[:count]


def write(documents: list[inputs.Document], models: list[inputs.Model]) -> None:
    """Every document's hard words, from outputs/words/, to outputs/results/hard_words.csv: the hardest
    of the words outside links and handles."""
    HARD_WORDS.parent.mkdir(parents=True, exist_ok=True)
    with HARD_WORDS.open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["doc_id", "rank", "start", "first", "end", "median_loss", "before", "word"])
        for document in documents:
            losses = panel.load(document, models)
            if losses is None:
                msg = f"No current outputs/words/ file for {document.doc_id}: run make words"
                raise ValueError(msg)
            data = document.text.encode("utf-8")
            median = np.median(losses.loss, axis=0)
            played = np.flatnonzero(~words.left_out(document.text, losses.words))
            for rank, index in enumerate(played[hardest(losses.loss[:, played])], start=1):
                word = losses.words[index]
                before = " ".join(data[: word.first].decode("utf-8")[-BEFORE:].split())
                text = data[word.first : word.end].decode("utf-8")
                writer.writerow(
                    [
                        document.doc_id,
                        rank,
                        word.start,
                        word.first,
                        word.end,
                        f"{median[index]:.3f}",
                        before,
                        text,
                    ]
                )


def read() -> list[HardWord]:
    """outputs/results/hard_words.csv, in its order: by document, hardest word first."""
    with HARD_WORDS.open(newline="") as handle:
        return [
            HardWord(
                row["doc_id"],
                int(row["rank"]),
                Word(int(row["start"]), int(row["first"]), int(row["end"])),
                float(row["median_loss"]),
            )
            for row in csv.DictReader(handle)
        ]
