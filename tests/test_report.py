from datetime import date
from pathlib import Path

import pytest
from everything_is_tokens import inputs

from shannon_game import answers, report
from shannon_game.closed import ClosedModel, Usage
from shannon_game.questions import GUESS, RANDOM, REAL, Candidate, Question

DOCUMENT = inputs.Document("web_a", "# T\nhi there you", published="2026-11-17T00:00:00+00:00", domain="web")
CANDIDATES = [
    Candidate("you", GUESS, 1, "good", 0.8),
    Candidate("there", REAL, 0, "", 0.0),
    Candidate("T", RANDOM, 0, "", 0.0),
    Candidate("the", GUESS, 1, "poor", 0.2),
]
FIRST, SECOND = Question("web_a", 6, CANDIDATES), Question("web_a", 12, CANDIDATES)
MODEL = ClosedModel("claude", "anthropic:claude", date(2026, 9, 1), 4.0, 0.2, 5.0, 20.0)
USAGE = Usage(input_tokens=1000, cache_read_tokens=0, cache_write_tokens=0, output_tokens=100)


def test_a_model_is_scored_once_it_has_answered_every_question(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    documents = {"web_a": DOCUMENT}
    shown = ["you", "there", "T", "the"]
    answers.save(MODEL, DOCUMENT, {6: answers.Answer(shown, [2, 1, 4, 3], "", 1, USAGE)})
    assert report.result(MODEL, documents, [FIRST, SECOND]) is None
    answers.save(
        MODEL,
        DOCUMENT,
        {
            6: answers.Answer(shown, [2, 1, 4, 3], "", 1, USAGE),
            12: answers.Answer(shown, None, "refused", 3, USAGE),
        },
    )
    found = report.result(MODEL, documents, [FIRST, SECOND])
    assert found is not None
    # one ranking in the expected order, one scored as chance
    assert (found.score.real, found.score.random, found.score.order) == (0.75, 0.75, 0.75)
    assert (found.score.first, found.score.unranked) == (0.5, 1)
    assert found.usd == pytest.approx(2 * (1000 * 4.0 + 100 * 20.0) / 1_000_000)
    report.write([found])
    assert (
        report.MODELS.read_text().splitlines()[0]
        == "model,score,real,random,order,first,unranked,questions,usd,usd_per_1000"
    )
    assert report.table([found]).splitlines()[1].split()[0] == "claude"
