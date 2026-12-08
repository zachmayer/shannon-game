from datetime import date
from pathlib import Path

import pytest
from everything_is_tokens import inputs

from shannon_game import answers, report, score
from shannon_game.closed import ClosedModel, Usage
from shannon_game.questions import DECOY, GUESS, RANDOM, REAL, Candidate, Question

DOCUMENT = inputs.Document("web_a", "# T\nhi there you", published="2026-11-17T00:00:00+00:00", domain="web")
CANDIDATES = [
    Candidate("you", GUESS, 1, "good", 0.8),
    Candidate("there", REAL, 0, "", 0.0),
    Candidate("T", RANDOM, 0, "", 0.0),
    Candidate("the", GUESS, 1, "poor", 0.2),
    Candidate("thou", DECOY, 0, "", 0.0),
]
FIRST, SECOND = Question("web_a", 6, CANDIDATES), Question("web_a", 12, CANDIDATES)
MODEL = ClosedModel("claude", "anthropic:claude", date(2026, 9, 1), 4.0, 0.2, 5.0, 20.0)
USAGE = Usage(input_tokens=1000, cache_read_tokens=0, cache_write_tokens=0, output_tokens=100)


def test_a_model_is_scored_once_it_has_answered_every_question(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    documents = {"web_a": DOCUMENT}
    shown = ["you", "there", "T", "the", "thou"]
    ranking = ["there", "thou", "you", "the", "T"]
    answers.save(MODEL, DOCUMENT, {6: answers.Answer(shown, ranking, "", 1, USAGE)})
    assert report.result(MODEL, documents, [FIRST, SECOND]) is None
    answers.save(
        MODEL,
        DOCUMENT,
        {
            6: answers.Answer(shown, ranking, "", 1, USAGE),
            12: answers.Answer(shown, None, "refused", 3, USAGE),
        },
    )
    found = report.result(MODEL, documents, [FIRST, SECOND])
    assert found is not None
    # one ranking in the expected order, one scored as chance
    assert (found.score.real, found.score.random, found.score.order) == (0.75, 0.75, 0.75)
    assert (found.score.first, found.score.unranked) == (0.5, 1)
    assert found.usd == pytest.approx(2 * (1000 * 4.0 + 100 * 20.0) / 1_000_000)
    report.write([found], [(1, 1)])
    assert report.MODELS.read_text().splitlines() == [
        "model,score,real,random,order,first,unranked,rank_low,rank_high,questions,usd,usd_per_1000",
        "claude,0.7500,0.7500,0.7500,0.7500,0.5000,1,1,1,2,0.01,6.00",
    ]
    assert report.table([found], [(1, 1)]).splitlines()[1].split()[:2] == ["1", "claude"]


def scored(name: str, real: list[float]) -> report.Result:
    """A model with one question in each of four documents, whose real-word part is as given."""
    by_document = {
        f"web_{index}": [score.Parts(real=value, random=0.5, order=0.5, first=False)]
        for index, value in enumerate(real)
    }
    parts = [parts for listed in by_document.values() for parts in listed]
    return report.Result(name, score.score(parts, unranked=0), 0.0, by_document)


def test_rank_ranges_resample_documents_within_domains() -> None:
    domains = {f"web_{index}": "web" for index in range(4)}
    # better beats worse on every document, so no resample can swap them
    better, worse = scored("better", [0.9, 0.8, 0.9, 0.8]), scored("worse", [0.6, 0.5, 0.6, 0.5])
    assert report.rank_ranges([better, worse], domains, resamples=200) == [(1, 1), (2, 2)]
    # these two trade places from document to document, so resamples disagree about which is first
    left, right = scored("left", [0.9, 0.1, 0.9, 0.1]), scored("right", [0.1, 0.9, 0.1, 0.9])
    assert report.rank_ranges([left, right], domains, resamples=200) == [(1, 2), (1, 2)]
