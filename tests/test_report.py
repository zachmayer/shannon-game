import csv
import re
from dataclasses import replace
from datetime import date
from pathlib import Path

import pytest
from stand_ins import post

from shannon_game import report
from shannon_game.answers import Answer, cache, control
from shannon_game.closed import ClosedModel, Usage
from shannon_game.questions import Question, by_document
from shannon_game.score import score

DOCUMENTS = {doc_id: post(doc_id, "# T\nhi there you") for doc_id in ("web_a", "web_b")}
FOUR, THREE = ("there", "you", "T", "the"), ("you", "there", "T")
# two questions of one document and one of another: the first and the third are the control's
FIRST, SECOND, THIRD = Question("web_a", 6, FOUR), Question("web_a", 12, THREE), Question("web_b", 6, FOUR)
QUESTIONS = [FIRST, SECOND, THIRD]
CLAUDE = ClosedModel("claude", "anthropic:claude", date(2026, 9, 1), 4.0, 0.2, 5.0, 20.0)
GPT = ClosedModel("gpt", "openai:gpt", date(2026, 10, 1), 2.0, 0.1, 2.5, 10.0)
GEMINI = ClosedModel("gemini", "google:gemini", date(2026, 8, 1), 1.0, 0.1, 1.0, 5.0)
README = (
    "# Bench\n\n<!-- frontier:start -->\nold\n<!-- frontier:end -->\n\n"
    "One line.\n\n<!-- results:start -->\nold\n<!-- results:end -->\n\n## Details\n"
)
Ranks = tuple[int, ...] | None  # the rank an answer gives each candidate, in the official order


def answer(question: Question, ranks: Ranks, thought: int) -> Answer:
    """An answer that gives the question's candidates those ranks, after thinking for as many tokens."""
    usage = Usage(1000, 0, 0, 100, thought)
    if ranks is None:
        return Answer(None, "refused", 3, usage, [])
    ranking = [candidate for _, candidate in sorted(zip(ranks, question.official, strict=True))]
    return Answer(ranking, None, 1, usage, [])


def save(model: ClosedModel, given: dict[Question, Ranks], thought_on: Question | None = None) -> None:
    """Save the model's answers, all but one of them given without thinking."""
    for doc_id, questions in by_document(list(given)).items():
        answers = {
            question: answer(question, given[question], 60 if question == thought_on else 0)
            for question in questions
        }
        cache.save(model, DOCUMENTS[doc_id], answers)


def read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip("|").split("|")]


@pytest.fixture
def run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Three models' answers: Claude's and GPT's to every question, Claude's to the control too, and
    Gemini's to one question."""
    monkeypatch.chdir(tmp_path)
    Path("README.md").write_text(README)
    save(CLAUDE, {FIRST: (1, 2, 3, 4), SECOND: None, THIRD: (2, 1, 3, 4)})
    save(GPT, {FIRST: (4, 3, 2, 1), SECOND: (1, 2, 3), THIRD: (2, 3, 1, 4)}, thought_on=THIRD)
    save(GEMINI, {FIRST: (1, 2, 3, 4)})
    save(control(CLAUDE), {FIRST: (2, 1, 3, 4), THIRD: (4, 3, 2, 1)})
    save(control(GPT), {FIRST: (1, 2, 3, 4)})  # one of the control's two questions


@pytest.mark.usefixtures("run")
def test_ranks_has_every_answer_of_each_model_that_answered_every_question() -> None:
    report.report([GPT, CLAUDE, GEMINI], DOCUMENTS, QUESTIONS)
    rows = read(report.RANKS)
    assert list(rows[0]) == [
        "model",
        "doc_id",
        "cut",
        "passage",
        "ranks",
        "requests",
        "input_tokens",
        "cache_read_tokens",
        "cache_write_tokens",
        "output_tokens",
        "reasoning_tokens",
        "usd",
    ]
    assert [(row["model"], row["doc_id"], row["cut"], row["passage"], row["ranks"]) for row in rows] == [
        ("gpt", "web_a", "6", "shown", "4 3 2 1"),  # each candidate's rank, in the official order
        ("gpt", "web_a", "12", "shown", "1 2 3"),
        ("gpt", "web_b", "6", "shown", "2 3 1 4"),  # its one control answer isn't the whole control: left out
        ("claude", "web_a", "6", "shown", "1 2 3 4"),
        ("claude", "web_a", "12", "shown", ""),  # no ranking
        ("claude", "web_b", "6", "shown", "2 1 3 4"),
        ("claude", "web_a", "6", "hidden", "2 1 3 4"),  # the control: the same questions, without the passage
        ("claude", "web_b", "6", "hidden", "4 3 2 1"),
    ]
    assert [row["requests"] for row in rows[3:6]] == ["1", "3", "1"]
    assert [row["reasoning_tokens"] for row in rows[:3]] == ["0", "0", "60"]
    tokens = ("input_tokens", "cache_read_tokens", "cache_write_tokens", "output_tokens")
    assert [rows[0][name] for name in tokens] == ["1000", "0", "0", "100"]
    assert float(rows[0]["usd"]) == pytest.approx((1000 * 2.0 + 100 * 10.0) / 1e6)


@pytest.mark.usefixtures("run")
def test_a_question_any_model_refused_is_dropped_for_every_model_and_counted() -> None:
    gave = Answer(None, f"{cache.REFUSED}: no", 1, Usage(1000, 0, 0, 0, 0), [])
    cache.save(GEMINI, DOCUMENTS[FIRST.doc_id], {FIRST: gave})  # though Gemini isn't reported itself
    table = report.report([GPT, CLAUDE, GEMINI], DOCUMENTS, QUESTIONS)
    assert table is not None
    assert table["questions"].to_dict() == {"gpt": 2, "claude": 2}
    assert {row["cut"] for row in read(report.RANKS) if row["doc_id"] == FIRST.doc_id} == {str(SECOND.cut)}
    rows = read(report.RANKS)  # the control drops it too, and a model's cost is of the questions left
    assert str(FIRST.cut) not in {row["cut"] for row in rows if row["doc_id"] == FIRST.doc_id}
    costs = [float(row["usd"]) for row in rows if row["model"] == "claude" and row["passage"] == "shown"]
    assert table["usd"]["claude"] == pytest.approx(sum(costs))
    assert "I dropped 1 questions" in Path("README.md").read_text()
    save(GEMINI, {SECOND: (1, 2, 3), THIRD: (1, 2, 3, 4)})  # and with the rest answered, it is
    cache.save(GEMINI, DOCUMENTS[FIRST.doc_id], {FIRST: gave, SECOND: answer(SECOND, (1, 2, 3), 0)})
    table = report.report([GPT, CLAUDE, GEMINI], DOCUMENTS, QUESTIONS)
    assert table is not None
    assert table["refused"].to_dict() == {"gemini": 1, "gpt": 0, "claude": 0}


@pytest.mark.usefixtures("run")
def test_a_model_left_out_is_named_and_what_it_refused_stays_in_for_the_others() -> None:
    gave = Answer(None, f"{cache.REFUSED}: no", 1, Usage(1000, 0, 0, 0, 0), [])
    cache.save(GEMINI, DOCUMENTS[FIRST.doc_id], {FIRST: gave})
    table = report.report([GPT, CLAUDE, replace(GEMINI, left_out="it refused a lot")], DOCUMENTS, QUESTIONS)
    assert table is not None
    assert table["questions"].to_dict() == {"gpt": 3, "claude": 3}
    assert "I left out gemini: it refused a lot." in Path("README.md").read_text().splitlines()


@pytest.mark.usefixtures("run")
def test_the_opus_chart_shows_a_left_out_opus_on_the_questions_no_opus_refused() -> None:
    gone = replace(CLAUDE, name="claude-opus-1", left_out="it refused a lot")
    here = replace(CLAUDE, name="claude-opus-2", released=date(2026, 9, 2))
    gave = Answer(None, f"{cache.REFUSED}: no", 1, Usage(1000, 0, 0, 0, 0), [])
    cache.save(gone, DOCUMENTS[FIRST.doc_id], {FIRST: gave, SECOND: answer(SECOND, (1, 2, 3), 0)})
    save(gone, {THIRD: (1, 2, 3, 4)})
    save(here, {FIRST: (4, 3, 2, 1), SECOND: (1, 2, 3), THIRD: (4, 3, 2, 1)})
    opus = report.opus_table([gone, here], DOCUMENTS, QUESTIONS)
    assert opus["questions"].to_dict() == {"claude-opus-1": 2, "claude-opus-2": 2}
    assert opus["score"].to_dict() == pytest.approx({"claude-opus-1": 1, "claude-opus-2": 0})
    report.report([gone, here, GPT], DOCUMENTS, QUESTIONS)
    assert "Opus 1<" in report.OPUS_CHART.read_text()
    assert "claude-opus-1 " not in report.CLOSED_SCORES.read_text()


@pytest.mark.usefixtures("run")
def test_a_control_question_any_model_refused_is_dropped_from_the_control_alone() -> None:
    gave = Answer(None, f"{cache.REFUSED}: no", 1, Usage(1000, 0, 0, 0, 0), [])
    cache.save(control(GPT), DOCUMENTS[FIRST.doc_id], {FIRST: gave})
    table = report.report([GPT, CLAUDE], DOCUMENTS, QUESTIONS)
    assert table is not None
    assert table["questions"].to_dict() == {"gpt": 3, "claude": 3}
    assert table["no_passage"]["claude"] == pytest.approx(score((4, 3, 2, 1)))


@pytest.mark.usefixtures("run")
def test_models_has_a_row_for_each_model_best_score_first() -> None:
    table = report.report([GPT, CLAUDE, GEMINI], DOCUMENTS, QUESTIONS)
    assert table is not None
    assert list(table.index) == ["claude", "gpt"]
    claude, gpt = read(report.CLOSED_SCORES)
    assert list(claude) == ["model", *report.MODEL_COLUMNS]
    assert (claude["model"], claude["questions"], claude["unranked"]) == ("claude", "3", "1")
    assert (claude["lab"], claude["released"]) == ("Anthropic", "2026-09-01")
    # the official order, no ranking (scored as a random one), and the top two swapped
    assert float(claude["score"]) == pytest.approx((1 + 0 + score((2, 1, 3, 4))) / 3)
    # drawing two documents with replacement gets one of them twice a quarter of the time
    ends = [float(claude["low"]), float(claude["high"])]
    assert ends == pytest.approx(sorted([(1 + 0) / 2, score((2, 1, 3, 4))]))
    assert float(claude["no_passage"]) == pytest.approx((score((2, 1, 3, 4)) - 1) / 2)
    # the answers with the passage alone, over the two documents asked about
    assert float(claude["usd"]) == pytest.approx(3 * 0.006)
    assert float(claude["usd_per_1000"]) == pytest.approx(1000 * 3 * 0.006 / 2)
    assert (gpt["model"], gpt["unranked"], gpt["lab"], gpt["no_passage"]) == ("gpt", "0", "OpenAI", "")
    assert float(gpt["score"]) == pytest.approx((-1 + 1 + score((2, 3, 1, 4))) / 3)
    # one of its three answers came after thinking
    assert (float(claude["thought"]), float(gpt["thought"])) == (0, pytest.approx(1 / 3))


@pytest.mark.usefixtures("run")
def test_the_readme_gets_the_ranking_its_notes_and_the_chart() -> None:
    report.report([GPT, CLAUDE, GEMINI], DOCUMENTS, QUESTIONS)
    readme = Path("README.md").read_text()
    before, rest = readme.split("<!-- results:start -->\n")
    block, after = rest.split("\n<!-- results:end -->")
    assert before.startswith("# Bench\n\n<!-- frontier:start -->\n| Model")
    assert before.endswith(" |\n<!-- frontier:end -->\n\nOne line.\n\n")
    assert after == "\n\n## Details\n"
    lines = block.splitlines()
    assert cells(lines[0]) == [
        "Rank",
        "Model",
        "Score",
        "No answer",
        "Thought",
        "Cost per 1,000 documents",
        "Lab",
        "Released",
    ]
    claude = (1 + score((2, 1, 3, 4))) / 3
    assert [cells(line) for line in lines[2:4]] == [
        ["1", "claude", f"{claude:.3f}", "33%", "0%", "$9.00", "Anthropic", "2026-09-01"],
        ["2", "gpt", f"{score((2, 3, 1, 4)) / 3:.3f}", "0%", "33%", "$4.50", "OpenAI", "2026-10-01"],
    ]
    assert lines[5].startswith(f"{report.THOUGHT_NOTE} The ranking is noisy: models within about ")
    assert lines[7] == report.NO_ANSWER_NOTE
    assert lines[9].endswith(
        "(docs/charts/all.svg)](https://github.com/zachmayer/shannon-game/raw/main/docs/charts/all.svg)"
    )
    assert lines[11] == "Open the chart and hover over a point to see which model it is."
    svg = report.CHART.read_text()
    assert re.search(rf"<title>claude: score {claude:.3f} \(.*?\), \$9.00 per 1,000 documents,", svg)
    assert "<title>gemini" not in svg  # it hasn't answered every question


@pytest.mark.usefixtures("run")
@pytest.mark.parametrize(("price", "names"), [(10.0, ["claude", "gpt"]), (100.0, ["claude"])])
def test_the_readme_gets_the_models_that_none_beats_on_both_score_and_cost(
    price: float, names: list[str]
) -> None:
    report.report([replace(GPT, output_usd=price), CLAUDE], DOCUMENTS, QUESTIONS)
    _, rest = Path("README.md").read_text().split("<!-- frontier:start -->\n")
    heading, _, *rows = rest.split("\n<!-- frontier:end -->")[0].splitlines()
    assert cells(heading) == ["Model", "Score", "Cost per 1,000 documents"]
    assert [cells(row)[0] for row in rows] == names
    assert cells(rows[0]) == ["claude", f"{(1 + score((2, 1, 3, 4))) / 3:.3f}", "$9.00"]


def test_a_report_on_no_answers_says_so(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    Path("README.md").write_text(README)
    save(GEMINI, {FIRST: (1, 2, 3, 4)})
    assert report.report([GPT, CLAUDE, GEMINI], DOCUMENTS, QUESTIONS) is None
    assert report.RANKS.read_text() == ",".join(report.RANK_COLUMNS) + "\n"
    assert report.CLOSED_SCORES.read_text() == ",".join(["model", *report.MODEL_COLUMNS]) + "\n"
    assert Path("README.md").read_text() == README.replace("old", report.NOT_YET)
    assert not report.CHART.exists()


@pytest.mark.usefixtures("run")
def test_a_model_released_once_the_month_began_is_marked_and_its_cutoff_reported() -> None:
    late = replace(GPT, released=date(2026, 11, 1), cutoff=date(2026, 6, 30))
    report.report([late, CLAUDE], DOCUMENTS, QUESTIONS)
    claude, gpt = read(report.CLOSED_SCORES)
    assert (claude["released"], claude["cutoff"]) == ("2026-09-01", "")
    assert (gpt["released"], gpt["cutoff"]) == ("2026-11-01", "2026-06-30")
    lines = Path("README.md").read_text().splitlines()
    (marked,) = [line for line in lines if report.LATE in line and line.startswith("|")]
    assert cells(marked)[1::6] == ["gpt", "2026-11-01\\*"]
    assert report.LATE_NOTE in lines


@pytest.mark.usefixtures("run")
def test_a_model_let_in_on_a_supposed_cutoff_has_its_own_mark_and_reports_no_cutoff() -> None:
    late = replace(GPT, released=date(2026, 11, 1), supposed_cutoff=date(2026, 10, 31))
    report.report([late, CLAUDE], DOCUMENTS, QUESTIONS)
    assert read(report.CLOSED_SCORES)[1]["cutoff"] == ""
    lines = Path("README.md").read_text().splitlines()
    (marked,) = [line for line in lines if report.SUPPOSED in line and line.startswith("|")]
    assert cells(marked)[1::6] == ["gpt", "2026-11-01†"]
    assert report.SUPPOSED_NOTE in lines
    assert report.LATE_NOTE not in lines


@pytest.mark.usefixtures("run")
def test_a_ranking_of_models_released_before_the_month_has_no_mark() -> None:
    report.report([GPT, CLAUDE], DOCUMENTS, QUESTIONS)
    assert report.LATE not in Path("README.md").read_text()


@pytest.mark.usefixtures("run")
def test_one_model_or_one_document_has_no_swap_note() -> None:
    report.report([CLAUDE], DOCUMENTS, QUESTIONS)
    assert "could swap" not in Path("README.md").read_text()


@pytest.mark.usefixtures("run")
def test_one_answer_with_thinking_is_distinct_from_none() -> None:
    table = report.report([GPT], DOCUMENTS, QUESTIONS)
    assert table is not None
    table.loc["gpt", "thought"] = 1 / 220
    assert cells(report.ranking(table, {}).splitlines()[-1])[4] == "<1%"
