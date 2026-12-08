"""A month of two short documents, from the open models' scores to the README's ranking, through every sg
command. Stand-ins take the place of the open models' tokenizers, the GPU that samples and the labs' APIs."""

import csv
import json
from collections import Counter
from collections.abc import Iterator
from dataclasses import asdict, replace
from pathlib import Path

import pytest
from click.testing import CliRunner
from everything_is_tokens.score import ModelSpec
from pydantic_ai.messages import ModelRequest
from stand_ins import OPEN_MODEL, candidates, content, labs_answer, save_score, whitespace_tokenizer

from shannon_game import cli, closed, panel, picks, report, score
from shannon_game.samples import SAMPLES_PER_CUT, Cuts, cache

TEXTS = {
    "post_a": "# Cats\n\nThe quick café cat sat on one warm mat today.",
    "post_b": "# Dogs\n\nA loud dog ran past that old red barn again.",
}
QUESTIONS = 20  # every word but each document's last: nothing shows where that one ends
FRONT_MATTER = "---\npublished: 2026-11-17T00:00:00+00:00\ndomain: commentary\n---\n\n"
CLOSED_MODELS = """
[reader]
api = "anthropic:reader"
released = 2026-09-01
usd = { input = 4, cache_read = 0.2, cache_write = 5, output = 20 }

[guesser]
api = "openai:guesser"
released = 2026-10-01
usd = { input = 2, cache_read = 0.1, cache_write = 2.5, output = 10 }
"""


@pytest.fixture(autouse=True)
def _month(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A folder with all a month starts from: this repo's inputs, and everything-is-tokens' results."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(panel, "tokenizer", whitespace_tokenizer)
    for folder in (panel.DOCUMENTS, panel.OPEN_SCORES.parent, closed.CLOSED_MODELS.parent):
        folder.mkdir(parents=True)
    for doc_id, text in TEXTS.items():
        (panel.DOCUMENTS / f"{doc_id}.md").write_text(FRONT_MATTER + text)
    models = [OPEN_MODEL, replace(OPEN_MODEL, name="big")]
    for model in models:
        entry = [f"{key} = {json.dumps(value)}\n" for key, value in asdict(model).items() if key != "name"]
        with panel.OPEN_MODELS.open("a") as file:
            file.write(f"[{model.name}]\n{''.join(entry)}")
        for document in panel.documents().values():
            tokens = whitespace_tokenizer(model.hf, model.revision).encode(document.text)
            save_score(panel.SCORES, document, model, [-1.0] * len(tokens))
    panel.OPEN_SCORES.write_text("model,score\ntiny,0.2\nbig,0.8\n")
    closed.CLOSED_MODELS.write_text(CLOSED_MODELS)
    report.README.write_text("# Bench\n\n<!-- results:start -->\n<!-- results:end -->\n")


def sg(*arguments: str, fails: bool = False) -> str:
    """What an sg command prints. One that fails says why, with no traceback."""
    result = CliRunner().invoke(cli.main, arguments, catch_exceptions=False)
    assert (result.exit_code != 0) == fails, result.output
    return result.output


def sample(_spec: ModelSpec, documents: list[Cuts]) -> Iterator[list[list[str]]]:
    """A GPU's samples at every cut, none of them the document's own next word."""
    for _, cuts in documents:
        yield [[f" wrong{number} and" for number in range(SAMPLES_PER_CUT)] for _ in cuts]


def rank(api: str, request: ModelRequest) -> list[str]:
    """The reader has read the posts: it ranks the next word first. The guesser ranks the candidates as they
    come, and so does the reader where it isn't shown the post."""
    words = candidates(request)
    shown = "".join(piece for piece in content(request) if isinstance(piece, str))
    if api == "openai:guesser" or "<document>" not in shown:
        return words
    before = shown.removeprefix("<document>\n").split("\n</document>")[0]
    real = {text.removeprefix(before).split()[0] for text in TEXTS.values() if text.startswith(before)}
    return sorted(words, key=lambda word: word not in real)


def test_a_month_runs_from_its_scores_to_its_ranking(monkeypatch: pytest.MonkeyPatch) -> None:
    sg("words")
    assert "22 picked words" in sg("picks")
    assert "run make samples" in sg("questions", fails=True)
    model, documents = panel.best_open_model(), panel.documents()
    cuts = {documents[doc_id]: [word.cut for word in words] for doc_id, words in picks.read().items()}
    list(cache.run(model, cache.missing(model, cuts), sample))
    assert f"{QUESTIONS} questions of 22 picked words" in sg("questions")
    assert report.NOT_YET in sg("report")

    everyone = ("--model", "reader", "--model", "guesser")
    assert "Not in inputs/models.toml: nobody" in sg("answers", "--model", "nobody", "--cap", "1", fails=True)
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    assert "ANTHROPIC_API_KEY" in sg("answers", *everyone, "--cap", "1", fails=True)
    labs_answer(monkeypatch, rank)
    assert "the cap of $1e-06 is spent" in sg("answers", *everyone, "--cap", "0.000001", fails=True)
    assert "not reported: reader" in sg("report")
    assert f"reader: {QUESTIONS} of {QUESTIONS} questions answered" in sg("answers", *everyone, "--cap", "1")
    assert "reader: 0 questions to ask" in sg("answers", *everyone, "--cap", "1")
    assert "reader.no-document: 4 of 4" in sg("answers", *everyone, "--cap", "1", "--no-document")

    sg("report")
    with report.RANKS.open(newline="") as file:
        rows = Counter((row["model"], row["document"]) for row in csv.DictReader(file))
    assert rows == {
        ("reader", "shown"): QUESTIONS,
        ("guesser", "shown"): QUESTIONS,
        ("reader", "hidden"): 4,
        ("guesser", "hidden"): 4,
    }
    with report.CLOSED_SCORES.open(newline="") as file:
        scores = {row["model"]: float(row[score.HEADLINE]) for row in csv.DictReader(file)}
    assert list(scores) == ["reader", "guesser"]  # best first
    assert scores["reader"] == 1
    assert 0 < scores["guesser"] < 1
    ranking = [line.split("|")[1:4] for line in report.README.read_text().splitlines() if line[:1] == "|"]
    assert [[cell.strip() for cell in row] for row in ranking[2:]] == [
        ["1", "reader", "1.000"],
        ["2", "guesser", f"{scores['guesser']:.3f}"],
    ]
    assert report.CHART.exists()
