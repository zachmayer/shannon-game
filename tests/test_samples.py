"""Samples: the settings, a cut's seed and the cache in outputs/samples/. The sampler here is a stand-in that
writes the seed vLLM would be given, so a test reads which draw it got."""

import json
from collections.abc import Iterator
from dataclasses import asdict, replace
from pathlib import Path

import pytest
from stand_ins import OPEN_MODEL, post
from tokenizers import Tokenizer, decoders, models

from shannon_game import samples
from shannon_game.month import OpenModel
from shannon_game.samples import SAMPLES_PER_CUT, SAMPLING, SEED_BYTES, Cuts, Sample, cache, cut_seed

DOCUMENT = post("web_a", "# T\nhi there")
FILE = Path("outputs/samples/web_a/tiny.json")


def seeded(text: str, cut: int) -> list[Sample]:
    """A cut's samples, each writing its seed: the cut's for its first, then counting up, as vLLM does."""
    return [Sample(f" {cut_seed(text, cut) + n}", " and", -1.5) for n in range(SAMPLES_PER_CUT)]


def seeds(_model: OpenModel, documents: list[Cuts]) -> Iterator[list[list[Sample]]]:
    for text, cuts in documents:
        yield [seeded(text, cut) for cut in cuts]


def one_short(model: OpenModel, documents: list[Cuts]) -> Iterator[list[list[Sample]]]:
    """seeds, without each cut's last sample."""
    for written in seeds(model, documents):
        yield [drawn[:-1] for drawn in written]


def test_the_settings_that_samples_are_paid_for_under() -> None:
    assert SAMPLING == (
        "vllm 0.35.0rc1.dev588+g5c0925c5b, transformers 5.26.0, bfloat16, sampler 2, 4000 tokens before, "
        "7 new, 48 samples, temperature 1.0, seed 0"
    )


def test_a_cuts_seed_comes_from_the_seed_and_the_text_before_the_cut(monkeypatch: pytest.MonkeyPatch) -> None:
    seed = cut_seed(DOCUMENT.text, 6)
    assert seed == cut_seed("# T\nhi folks", 6)  # what follows the cut doesn't count
    others = [cut_seed(DOCUMENT.text, 3), cut_seed("# U\nhi there", 6)]  # another cut, another text before
    monkeypatch.setattr(samples, "SEED", samples.SEED + 1)
    others.append(cut_seed(DOCUMENT.text, 6))
    # vLLM seeds a cut's nth sample n higher, so no other cut's samples may be seeded near this cut's
    near = set(range(seed, seed + 1000))
    assert all(near.isdisjoint(range(other, other + 1000)) for other in others)
    assert 0 <= seed < 2 ** (8 * SEED_BYTES)  # room in an int64 for every sample after the first


def test_a_sample_is_a_phrase_of_six_tokens_their_probability_and_what_the_seventh_wrote() -> None:
    words = ["hi", " one", " two", " three", " four", " five", " six", "ty", " more"]
    tokens = list(range(len(words)))

    def decode(ids: list[int]) -> str:
        return "".join(words[token] for token in ids)

    drawn = samples.sample(decode, [0], tokens[1:8], [-1.0, -2.0, -3.0, -4.0, -5.0, -6.0, -7.0])
    assert drawn == Sample(" one two three four five six", "ty", -21.0)
    ended = samples.sample(decode, [0], tokens[1:3], [-1.0, -2.0])  # the model ended the text
    assert ended == Sample(" one two", "", -3.0)


def test_a_continuation_keeps_the_space_its_first_token_loses_decoded_alone() -> None:
    tokenizer = Tokenizer(models.WordLevel({"▁hi": 0, "▁there": 1, ",": 2}, unk_token=","))
    tokenizer.decoder = decoders.Metaspace()
    assert tokenizer.decode([1]) == "there"
    assert samples.continuation(tokenizer.decode, [0], [1, 2]) == " there,"
    assert samples.continuation(tokenizer.decode, [0], []) == ""  # the model ended the text at once


def test_tokens_that_change_the_text_before_them_are_refused() -> None:
    tokenizer = Tokenizer(models.WordLevel({"Ã": 0, "©": 1}, unk_token="Ã"))  # the two bytes of é
    tokenizer.decoder = decoders.ByteLevel()
    with pytest.raises(ValueError, match="decodes differently once it's continued"):
        samples.continuation(tokenizer.decode, [0], [1])


def test_samples_are_saved_per_pair_and_only_missing_cuts_are_sampled(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    assert cache.missing(OPEN_MODEL, {DOCUMENT: [3, 6]}) == {DOCUMENT: [3, 6]}
    lines = list(cache.run(OPEN_MODEL, {DOCUMENT: [3]}, seeds))
    assert lines == ["tiny  web_a  cuts=1 samples=48"]
    assert cache.path("web_a", "tiny") == FILE
    record = json.loads(FILE.read_text())
    first = seeded(DOCUMENT.text, 3)
    assert record["samples"] == {"3": [asdict(sample) for sample in first]}  # every sample of the cut
    assert (record["text_sha256"], record["sampling"]) == (DOCUMENT.sha256, SAMPLING)
    assert cache.missing(OPEN_MODEL, {DOCUMENT: [3, 6]}) == {DOCUMENT: [6]}
    list(cache.run(OPEN_MODEL, {DOCUMENT: [6]}, seeds))
    assert cache.missing(OPEN_MODEL, {DOCUMENT: [3, 6]}) == {}
    both = cache.cached(DOCUMENT, OPEN_MODEL)
    assert sorted(both) == [3, 6]
    assert both[3] == first  # adding a cut leaves the first one's samples as they were


def test_a_rerun_draws_the_same_samples_whichever_cuts_are_asked_together(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    list(cache.run(OPEN_MODEL, {DOCUMENT: [3]}, seeds))
    list(cache.run(OPEN_MODEL, {DOCUMENT: [6]}, seeds))
    one_at_a_time = cache.cached(DOCUMENT, OPEN_MODEL)
    monkeypatch.setattr(cache, "SAMPLES", tmp_path / "again")
    list(cache.run(OPEN_MODEL, {DOCUMENT: [6, 1, 3]}, seeds))
    together = cache.cached(DOCUMENT, OPEN_MODEL)
    assert sorted(together) == [1, 3, 6]
    assert {cut: together[cut] for cut in (3, 6)} == one_at_a_time


def test_changed_settings_make_samples_stale_and_sampling_again_replaces_them(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    list(cache.run(OPEN_MODEL, {DOCUMENT: [3, 6]}, seeds))
    assert cache.stale(OPEN_MODEL, [DOCUMENT]) == []
    monkeypatch.setattr(cache, "SAMPLING", "other settings")
    assert cache.cached(DOCUMENT, OPEN_MODEL) == {}
    assert cache.missing(OPEN_MODEL, {DOCUMENT: [3, 6]}) == {DOCUMENT: [3, 6]}
    assert cache.stale(OPEN_MODEL, [DOCUMENT]) == [FILE]  # what the entrypoint stops at
    list(cache.run(OPEN_MODEL, {DOCUMENT: [6]}, seeds))
    assert sorted(cache.cached(DOCUMENT, OPEN_MODEL)) == [6]  # the first settings' samples are gone


def test_a_changed_text_or_model_makes_its_samples_stale(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    list(cache.run(OPEN_MODEL, {DOCUMENT: [3]}, seeds))
    edited = post("web_a", "# T\nhi there!")
    moved = replace(OPEN_MODEL, revision="def")
    assert cache.cached(edited, OPEN_MODEL) == {}
    assert cache.cached(DOCUMENT, moved) == {}
    assert cache.stale(OPEN_MODEL, [edited]) == [FILE]
    assert cache.stale(moved, [DOCUMENT]) == [FILE]


def test_a_cut_that_comes_back_a_sample_short_is_refused_and_not_saved(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    with pytest.raises(ValueError, match="tiny didn't write 48 samples at every cut of web_a"):
        list(cache.run(OPEN_MODEL, {DOCUMENT: [3]}, one_short))
    assert not FILE.exists()


def test_the_plan_says_the_model_its_gpu_and_what_is_left_to_sample(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    list(cache.run(OPEN_MODEL, {DOCUMENT: [3]}, seeds))
    cuts = {DOCUMENT: [1, 3, 6]}
    assert cache.plan(OPEN_MODEL, cuts, cache.missing(OPEN_MODEL, cuts)).splitlines() == [
        "tiny on L4",
        "  documents: 1",
        "  cuts: 2 of 3 (1 already sampled)",
        "  samples at each cut: 48, of 7 tokens: 96 continuations",
    ]
