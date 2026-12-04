"""Hard words: the words of a document the closed models are asked about."""

import numpy as np

BET = np.log(2)  # in nats: a loss under this is a chance over one half, so the model's own guess was the word


def hardest(loss: np.ndarray, count: int, bettors: int) -> np.ndarray:
    """The count hardest words' indices, hardest first, from each panel model's loss on each word
    ([model, word], in nats). A word is as hard as its median loss across the models. Only words that at
    least `bettors` models bet on (gave more than an even chance) are in the running: with 1, some open
    model's own guess was the word, so it can be known; with 0, every word runs. Ties go to the earlier
    word."""
    median = np.median(loss, axis=0)
    running = np.flatnonzero((loss < BET).sum(axis=0) >= bettors)
    return running[np.argsort(-median[running], kind="stable")][:count]
