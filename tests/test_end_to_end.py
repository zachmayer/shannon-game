"""A month of two documents, from their text to the README's ranking, through every sg command. Stand-ins take
the place of the open model's tokenizer, the GPU that samples and the labs' APIs."""

import csv
import json
import re
from collections import Counter
from collections.abc import Iterator
from pathlib import Path

import pytest
from click.testing import CliRunner
from stand_ins import candidates, labs_answer, whitespace_tokenizer

from shannon_game import cli, closed, month, page, phrases, questions, report
from shannon_game.answers import EVERY, engine
from shannon_game.answers import cache as answers_cache
from shannon_game.month import GEMMA, OpenModel
from shannon_game.questions import COUNT
from shannon_game.samples import SAMPLES_PER_CUT, Cuts, Sample, cache

TEXTS = {
    f"post_{animal}": f"# One [{animal}](https://example.com) post\n\n"
    + " ".join(f"{animal}{number}" for number in range(500))
    for animal in ("cat", "dog")
}
QUESTIONS = len(TEXTS) * COUNT
CONTROL = len(TEXTS) * len(range(0, COUNT, EVERY))
FRONT_MATTER = (
    "---\nurl: https://example.com\npublished: 2026-11-17T00:00:00+00:00\nauthors: Zvi Mowshowitz\n---\n\n"
)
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
    """A folder with all a month starts from."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(month, "tokenizer", whitespace_tokenizer)
    month.DOCUMENTS.mkdir(parents=True)
    for doc_id, text in TEXTS.items():
        (month.DOCUMENTS / f"{doc_id}.md").write_text(FRONT_MATTER + text)
    closed.CLOSED_MODELS.write_text(CLOSED_MODELS)
    blocks = [f"<!-- {name}:start -->\n<!-- {name}:end -->\n" for name in (report.FRONTIER, report.RESULTS)]
    report.README.write_text("\n".join(["# Bench\n", *blocks]))


def sg(*arguments: str, fails: bool = False) -> str:
    """What an sg command prints. One that fails says why, with no traceback."""
    result = CliRunner().invoke(cli.main, arguments, catch_exceptions=False)
    assert (result.exit_code != 0) == fails, result.output
    return result.output


def sample(_model: OpenModel, documents: list[Cuts]) -> Iterator[list[list[Sample]]]:
    """A GPU's samples at every cut, each less likely than the one before."""
    drawn = [Sample(f" wrong{number:02} and so on", " ", -float(number)) for number in range(SAMPLES_PER_CUT)]
    for _, cuts in documents:
        yield [drawn for _ in cuts]


def rank(api: str, prompt: str) -> list[str]:
    """The reader has read the posts: it gives the official order. The guesser ranks the candidates as they
    come, and so does the reader where it isn't shown the passage."""
    shown = candidates(prompt)
    passage = re.search("<passage>\n(.*)\n</passage>", prompt, re.DOTALL)
    if api == "openai:guesser" or passage is None:
        return shown
    (document,) = [document for document in month.documents().values() if passage[1] in document.text]
    _, after = document.text.split(passage[1])
    real = next(candidate for candidate in shown if after.startswith(f" {candidate} "))
    return sorted(shown, key=lambda candidate: (candidate != real, "wrong" not in candidate, candidate))


def test_a_month_runs_from_its_documents_to_its_ranking(monkeypatch: pytest.MonkeyPatch) -> None:
    assert "make samples" in sg("questions", fails=True)
    tokenizer = month.tokenizer(GEMMA.hf, GEMMA.revision)
    cuts = {
        document: [place.start for place in phrases.pick(doc_id, phrases.find(document.text, tokenizer))]
        for doc_id, document in month.documents().items()
    }
    list(cache.run(GEMMA, cache.missing(GEMMA, cuts), sample))
    assert f"{QUESTIONS} questions" in sg("questions")
    sg("page")
    (posts,) = re.findall('id="posts">(.*?)</script>', page.PAGE.read_text(), re.DOTALL)
    assert [question["prompt"] for post in json.loads(posts) for question in post["questions"]] == [
        engine.prompt(question, month.documents()[question.doc_id].text) for question in questions.read()
    ]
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
    hidden = sg("answers", *everyone, "--cap", "1", "--no-passage")
    assert f"reader.no-passage: {CONTROL} of {CONTROL}" in hidden

    sg("report")
    with report.RANKS.open(newline="") as file:
        rows = Counter((row["model"], row["passage"]) for row in csv.DictReader(file))
    assert rows == {
        ("reader", "shown"): QUESTIONS,
        ("guesser", "shown"): QUESTIONS,
        ("reader", "hidden"): CONTROL,
        ("guesser", "hidden"): CONTROL,
    }
    with report.CLOSED_SCORES.open(newline="") as file:
        scores = {row["model"]: float(row["score"]) for row in csv.DictReader(file)}
    assert list(scores) == ["reader", "guesser"]  # best first
    assert scores["reader"] == pytest.approx(1)
    assert scores["guesser"] < 1
    _, results = report.README.read_text().split("<!-- results:start -->")
    ranking = [line.split("|")[1:4] for line in results.splitlines() if line[:1] == "|"]
    assert [[cell.strip() for cell in row] for row in ranking[2:]] == [
        ["1", "reader", "1.000"],
        ["2", "guesser", f"{scores['guesser']:.3f}"],
    ]
    assert report.CHART.exists()

    monkeypatch.setattr(answers_cache, "ASKING", "another way")
    assert "4 files hold answers asked another way" in sg("answers", *everyone, "--cap", "1", fails=True)
