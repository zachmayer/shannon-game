import csv
import math
from dataclasses import replace
from datetime import date
from pathlib import Path

import pytest
from everything_is_tokens import inputs

from shannon_game import answers, report
from shannon_game.closed import ClosedModel, Usage
from shannon_game.questions import REAL, SAMPLED, Candidate, Question

PUBLISHED = "2026-11-17T00:00:00+00:00"
DOCUMENTS = {
    doc_id: inputs.Document(doc_id, "# T\nhi there you", published=PUBLISHED, domain="web")
    for doc_id in ("web_a", "web_b")
}
FOUR = [
    Candidate("you", SAMPLED),
    Candidate("there", REAL),
    Candidate("T", SAMPLED),
    Candidate("the", SAMPLED),
]
THREE = [Candidate("you", REAL), Candidate("there", SAMPLED), Candidate("T", SAMPLED)]
# two questions of one document and one of another: the first and the third are the control's
ASKED = [Question("web_a", 6, FOUR), Question("web_a", 12, THREE), Question("web_b", 6, FOUR)]
CLAUDE = ClosedModel("claude", "anthropic:claude", date(2026, 9, 1), 4.0, 0.2, 5.0, 20.0)
GPT = ClosedModel("gpt", "openai:gpt", date(2026, 10, 1), 2.0, 0.1, 2.5, 10.0)
GEMINI = ClosedModel("gemini", "google:gemini", date(2026, 8, 1), 1.0, 0.1, 1.0, 5.0)
USAGE = Usage(input_tokens=1000, cache_read_tokens=0, cache_write_tokens=0, output_tokens=100)
README = "# Bench\n\nOne line.\n\n<!-- results:start -->\nold\n<!-- results:end -->\n\n## Details\n"


def answer(question: Question, place: int | None) -> answers.Answer:
    """An answer that ranks the question's real word at place: no ranking for None."""
    shown = [candidate.word for candidate in question.candidates]
    if place is None:
        return answers.Answer(shown, None, "refused", 3, USAGE)
    (real,) = [candidate.word for candidate in question.candidates if candidate.kind == REAL]
    others = [word for word in shown if word != real]
    return answers.Answer(shown, [*others[: place - 1], real, *others[place - 1 :]], "", 1, USAGE)


def save(model: ClosedModel, places: dict[tuple[str, int], int | None]) -> None:
    """Save the model's answers: the real word's place in each, by the question's document and start."""
    by_question = {(question.doc_id, question.start): question for question in ASKED}
    for doc_id, document in DOCUMENTS.items():
        found = {
            start: answer(by_question[doc, start], place)
            for (doc, start), place in places.items()
            if doc == doc_id
        }
        if found:
            answers.save(model, document, found)


def read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


@pytest.fixture
def run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Three models' answers: Claude's and GPT's to every question, Claude's to the control too, and
    Gemini's to one question."""
    monkeypatch.chdir(tmp_path)
    Path("README.md").write_text(README)
    save(CLAUDE, {("web_a", 6): 1, ("web_a", 12): None, ("web_b", 6): 2})
    save(GPT, {("web_a", 6): 3, ("web_a", 12): 1, ("web_b", 6): 4})
    save(GEMINI, {("web_a", 6): 1})
    save(answers.control(CLAUDE), {("web_a", 6): 2, ("web_b", 6): 4})
    save(answers.control(GPT), {("web_a", 6): 1})  # one of the control's two questions


@pytest.mark.usefixtures("run")
def test_ranks_has_a_row_for_each_answer_of_each_model_that_answered_every_question() -> None:
    report.report([GPT, CLAUDE, GEMINI], DOCUMENTS, ASKED)
    rows = read(report.RANKS)
    assert list(rows[0]) == [
        "model",
        "doc_id",
        "start",
        "document",
        "candidates",
        "place",
        "requests",
        "input_tokens",
        "cache_read_tokens",
        "cache_write_tokens",
        "output_tokens",
        "usd",
    ]
    found = [(row["model"], row["doc_id"], row["start"], row["document"], row["place"]) for row in rows]
    assert found == [
        ("gpt", "web_a", "6", "shown", "3"),
        ("gpt", "web_a", "12", "shown", "1"),
        ("gpt", "web_b", "6", "shown", "4"),  # its one control answer isn't the whole control: left out
        ("claude", "web_a", "6", "shown", "1"),
        ("claude", "web_a", "12", "shown", ""),  # no ranking
        ("claude", "web_b", "6", "shown", "2"),
        ("claude", "web_a", "6", "hidden", "2"),  # the control: the same questions, without the text
        ("claude", "web_b", "6", "hidden", "4"),
    ]
    assert [(row["candidates"], row["requests"]) for row in rows[3:6]] == [("4", "1"), ("3", "3"), ("4", "1")]
    tokens = ("input_tokens", "cache_read_tokens", "cache_write_tokens", "output_tokens")
    assert [rows[0][name] for name in tokens] == ["1000", "0", "0", "100"]
    assert float(rows[0]["usd"]) == pytest.approx((1000 * 2.0 + 100 * 10.0) / 1e6)


@pytest.mark.usefixtures("run")
def test_models_has_every_measure_of_each_models_answers_best_headline_first() -> None:
    table = report.report([GPT, CLAUDE, GEMINI], DOCUMENTS, ASKED)
    assert table is not None
    claude, gpt = read(report.CLOSED_SCORES)
    assert list(claude) == ["model", *report.MODEL_COLUMNS]
    assert (claude["model"], claude["questions"], claude["unranked"]) == ("claude", "3", "1")
    assert (claude["lab"], claude["released"]) == ("Anthropic", "2026-09-01")
    # first of four, no ranking among three (scored as chance, and never first), second of four
    assert float(claude["first"]) == pytest.approx(1 / 3)
    assert float(claude["mrr"]) == pytest.approx((1 + 11 / 18 + 1 / 2) / 3)
    assert float(claude["pairwise"]) == pytest.approx((1 + 1 / 2 + 2 / 3) / 3)
    assert float(claude["log2_place"]) == pytest.approx((0 + math.log2(6) / 3 + 1) / 3)
    # the control's two answers, second and fourth: the headline score, the mean reciprocal rank
    assert float(claude["no_document"]) == pytest.approx((1 / 2 + 1 / 4) / 2)
    # the answers with the text alone, over the two documents asked about
    assert float(claude["usd"]) == pytest.approx(3 * 0.006)
    assert float(claude["usd_per_1000"]) == pytest.approx(1000 * 3 * 0.006 / 2)
    assert (gpt["model"], gpt["unranked"], gpt["lab"], gpt["no_document"]) == ("gpt", "0", "OpenAI", "")
    assert float(gpt["mrr"]) == pytest.approx((1 / 3 + 1 + 1 / 4) / 3)
    assert float(gpt["pairwise"]) == pytest.approx((1 / 3 + 1 + 0) / 3)
    assert list(table.index) == ["claude", "gpt"]


@pytest.mark.usefixtures("run")
def test_the_readme_gets_the_ranking_its_notes_and_the_chart() -> None:
    report.report([GPT, CLAUDE, GEMINI], DOCUMENTS, ASKED)
    readme = Path("README.md").read_text()
    before, rest = readme.split("<!-- results:start -->\n")
    block, after = rest.split("\n<!-- results:end -->")
    assert (before, after) == ("# Bench\n\nOne line.\n\n", "\n\n## Details\n")
    lines = block.splitlines()
    assert [cell.strip() for cell in lines[0].strip("|").split("|")] == [
        "Rank",
        "Model",
        "Score",
        "Cost per 1,000 documents",
        "Lab",
        "Released",
    ]
    assert [[cell.strip() for cell in line.strip("|").split("|")] for line in lines[2:4]] == [
        ["1", "claude", "0.704", "$9.00", "Anthropic", "2026-09-01"],
        ["2", "gpt", "0.528", "$4.50", "OpenAI", "2026-10-01"],
    ]
    assert lines[5] == (
        "Ranking the candidates at random scores 0.551. Models within about 0.1 of each other could swap on "
        "another month's posts: the ranking is noisy."
    )
    assert lines[7].endswith(
        "(docs/charts/all.svg)](https://github.com/zachmayer/shannon-game/raw/main/docs/charts/all.svg)"
    )
    assert lines[9] == "Open the chart and hover over a point to see which model it is."
    svg = report.CHART.read_text()
    assert (
        "<title>claude: score 0.704, $9.00 per 1,000 documents, Anthropic, released 2026-09-01</title>" in svg
    )
    assert "<title>gemini" not in svg  # it hasn't answered every question


def test_a_report_on_no_answers_says_so(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    Path("README.md").write_text(README)
    save(GEMINI, {("web_a", 6): 1})
    assert report.report([GPT, CLAUDE, GEMINI], DOCUMENTS, ASKED) is None
    assert report.RANKS.read_text() == ",".join(report.RANK_COLUMNS) + "\n"
    assert report.CLOSED_SCORES.read_text() == ",".join(["model", *report.MODEL_COLUMNS]) + "\n"
    assert Path("README.md").read_text() == README.replace("old", report.NOT_YET)
    assert not report.CHART.exists()


@pytest.mark.usefixtures("run")
def test_a_model_released_once_the_month_began_is_marked_and_its_cutoff_reported() -> None:
    late = replace(GPT, released=date(2026, 11, 1), cutoff=date(2026, 6, 30))
    report.report([late, CLAUDE], DOCUMENTS, ASKED)
    claude, gpt = read(report.CLOSED_SCORES)
    assert (claude["released"], claude["cutoff"]) == ("2026-09-01", "")
    assert (gpt["released"], gpt["cutoff"]) == ("2026-11-01", "2026-06-30")
    lines = Path("README.md").read_text().splitlines()
    (marked,) = [line for line in lines if report.LATE in line and line.startswith("|")]
    assert [cell.strip() for cell in marked.strip("|").split("|")][1::4] == ["gpt", "2026-11-01\\*"]
    assert lines[lines.index(report.LATE_NOTE) - 2].startswith("Ranking the candidates at random scores")


@pytest.mark.usefixtures("run")
def test_a_ranking_of_models_released_before_the_month_has_no_mark() -> None:
    report.report([GPT, CLAUDE], DOCUMENTS, ASKED)
    assert report.LATE not in Path("README.md").read_text()


@pytest.mark.usefixtures("run")
def test_one_model_or_one_document_has_no_swap_note() -> None:
    report.report([CLAUDE], DOCUMENTS, ASKED)
    assert "Ranking the candidates at random scores 0.551.\n" in Path("README.md").read_text()


def test_chance_is_each_questions_own_by_its_number_of_candidates(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(report.score, "HEADLINE", "first")
    assert report.chance(ASKED) == pytest.approx((1 / 4 + 1 / 3 + 1 / 4) / 3)
