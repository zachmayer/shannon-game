"""Sampled continuations: the settings, a cut's seed, the cuts file and the cache in outputs/samples/. The
sampler here is a stand-in that writes the seed vLLM would be given, so a test reads which draw it got."""

import json
from collections.abc import Iterator
from pathlib import Path

import pytest
from everything_is_tokens import inputs
from everything_is_tokens.score import MAX_MODEL_LEN, SCORING, ModelSpec

from shannon_game.guess import CONTEXT, SEED_BYTES, Cuts, Sampling, sample_cache

MODEL = inputs.Model("m", "org/m", "abc", "L4", "<s>", False, True, False, 1.0, "bfloat16", False)  # noqa: FBT003 -- its fields
DOCUMENT = inputs.Document("web_a", "# T\nhi there", domain="web")  # its words' whitespace starts at 1, 3, 6
SAMPLING = Sampling(samples=3, new_tokens=24, temperature=1.0)
FILE = Path("outputs/samples/web_a/m.json")


def seeds(_spec: ModelSpec, documents: list[Cuts], sampling: Sampling) -> Iterator[list[list[str]]]:
    """A sampler that writes each sample's seed: the cut's for its first, then counting up, as vLLM does."""
    for text, cuts in documents:
        yield [[f" {sampling.cut_seed(text, cut) + n}" for n in range(sampling.samples)] for cut in cuts]


def one_short(spec: ModelSpec, documents: list[Cuts], sampling: Sampling) -> Iterator[list[list[str]]]:
    """seeds, without each cut's last sample."""
    for texts in seeds(spec, documents, sampling):
        yield [samples[:-1] for samples in texts]


def test_a_cut_s_seed_comes_from_the_settings_seed_and_the_text_before_the_cut() -> None:
    seed = SAMPLING.cut_seed(DOCUMENT.text, 6)
    # the same seed and the same text before: what follows the cut and the other settings don't count
    assert seed == Sampling(samples=8, new_tokens=5, temperature=0.5).cut_seed("# T\nhi folks", 6)
    reseeded = Sampling(samples=3, new_tokens=24, temperature=1.0, seed=1)
    others = [
        SAMPLING.cut_seed(DOCUMENT.text, 3),  # another cut
        SAMPLING.cut_seed("# U\nhi there", 6),  # another text before
        reseeded.cut_seed(DOCUMENT.text, 6),  # the next seed
    ]
    # vLLM seeds a cut's nth sample n higher, so no other cut's samples may be seeded near this cut's
    near = set(range(seed, seed + 1000))
    assert all(near.isdisjoint(range(other, other + 1000)) for other in others)
    assert 0 <= seed < 2 ** (8 * SEED_BYTES)  # room in an int64 for every sample after the first


def test_samples_are_saved_per_pair_and_only_missing_cuts_are_sampled(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    assert sample_cache.missing(MODEL, [(DOCUMENT, [3, 6])], SAMPLING) == [(DOCUMENT, [3, 6])]
    lines = list(sample_cache.run(MODEL, [(DOCUMENT, [3])], SAMPLING, seeds))
    assert lines == ["m  web_a  cuts=1 samples=3"]
    assert sample_cache.path("web_a", "m") == FILE
    record = json.loads(FILE.read_text())
    seed = SAMPLING.cut_seed(DOCUMENT.text, 3)
    assert record["samples"] == {"3": [f" {seed}", f" {seed + 1}", f" {seed + 2}"]}  # every sample of the cut
    assert (record["text_sha256"], record["sampling"]) == (DOCUMENT.sha256, SAMPLING.settings)
    assert sample_cache.missing(MODEL, [(DOCUMENT, [3, 6])], SAMPLING) == [(DOCUMENT, [6])]
    list(sample_cache.run(MODEL, [(DOCUMENT, [6])], SAMPLING, seeds))
    assert sample_cache.missing(MODEL, [(DOCUMENT, [3, 6])], SAMPLING) == []
    both = sample_cache.cached(DOCUMENT, MODEL, SAMPLING)
    assert sorted(both) == [3, 6]
    assert both[3] == record["samples"]["3"]  # adding a cut leaves the first one's samples as they were


def test_a_rerun_draws_the_same_samples_whichever_cuts_are_asked_together(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    list(sample_cache.run(MODEL, [(DOCUMENT, [3])], SAMPLING, seeds))
    list(sample_cache.run(MODEL, [(DOCUMENT, [6])], SAMPLING, seeds))
    one_at_a_time = sample_cache.cached(DOCUMENT, MODEL, SAMPLING)
    monkeypatch.setattr(sample_cache, "SAMPLES", tmp_path / "again")
    list(sample_cache.run(MODEL, [(DOCUMENT, [6, 1, 3])], SAMPLING, seeds))
    together = sample_cache.cached(DOCUMENT, MODEL, SAMPLING)
    assert sorted(together) == [1, 3, 6]
    assert {cut: together[cut] for cut in (3, 6)} == one_at_a_time


@pytest.mark.parametrize(
    "changed",
    [
        Sampling(samples=4, new_tokens=24, temperature=1.0),
        Sampling(samples=3, new_tokens=25, temperature=1.0),
        Sampling(samples=3, new_tokens=24, temperature=0.9),
        Sampling(samples=3, new_tokens=24, temperature=1.0, seed=1),
    ],
)
def test_a_changed_setting_makes_samples_stale_and_sampling_again_replaces_them(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, changed: Sampling
) -> None:
    monkeypatch.chdir(tmp_path)
    wanted = [(DOCUMENT, [3, 6])]
    list(sample_cache.run(MODEL, wanted, SAMPLING, seeds))
    assert sample_cache.stale(MODEL, wanted, SAMPLING) == []
    assert sample_cache.cached(DOCUMENT, MODEL, changed) == {}
    assert sample_cache.missing(MODEL, wanted, changed) == wanted
    assert sample_cache.stale(MODEL, wanted, changed) == [FILE]  # what the entrypoint stops at
    list(sample_cache.run(MODEL, [(DOCUMENT, [6])], changed, seeds))
    assert sorted(sample_cache.cached(DOCUMENT, MODEL, changed)) == [6]
    assert sample_cache.cached(DOCUMENT, MODEL, SAMPLING) == {}  # the first settings' samples are gone


def test_a_changed_text_or_model_makes_its_samples_stale(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    list(sample_cache.run(MODEL, [(DOCUMENT, [3])], SAMPLING, seeds))
    edited = inputs.Document("web_a", "# T\nhi there!", domain="web")
    moved = inputs.Model("m", "org/m", "def", "L4", "<s>", False, True, False, 1.0, "bfloat16", False)  # noqa: FBT003
    assert sample_cache.cached(edited, MODEL, SAMPLING) == {}
    assert sample_cache.cached(DOCUMENT, moved, SAMPLING) == {}
    assert sample_cache.stale(MODEL, [(edited, [3])], SAMPLING) == [FILE]
    assert sample_cache.stale(moved, [(DOCUMENT, [3])], SAMPLING) == [FILE]


def test_a_cut_that_comes_back_a_sample_short_is_refused_and_not_saved(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    with pytest.raises(ValueError, match="m didn't write 3 samples at every cut of web_a"):
        list(sample_cache.run(MODEL, [(DOCUMENT, [3])], SAMPLING, one_short))
    assert not FILE.exists()


def test_the_plan_says_the_model_its_gpu_and_what_is_left_to_sample(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    wanted = [(DOCUMENT, [1, 3, 6])]
    list(sample_cache.run(MODEL, [(DOCUMENT, [3])], SAMPLING, seeds))
    todo = sample_cache.missing(MODEL, wanted, SAMPLING)
    assert sample_cache.plan(MODEL, wanted, todo, SAMPLING).splitlines() == [
        "m on L4",
        "  documents: 1",
        "  cuts: 2 of the 3 listed (1 already sampled)",
        "  samples at each cut: 3, of 24 tokens: 6 continuations",
        "  temperature 1.0, seed 0",
    ]


def write_cuts(folder: Path, rows: list[str], header: str = "doc_id,start") -> Path:
    file = folder / "cuts.csv"
    file.write_text(header + "\n" + "\n".join(rows) + "\n")
    return file


def test_cuts_are_read_from_a_csv_in_the_documents_order_each_once(tmp_path: Path) -> None:
    second, unlisted = inputs.Document("web_b", "# U", domain="web"), inputs.Document("web_c", "# V")
    rows = ["web_b,one,1", "web_a,two,6", "web_a,two,3", "web_a,three,6"]  # a cut may be listed twice
    file = write_cuts(tmp_path, rows, header="doc_id,words,start")
    assert sample_cache.read_cuts(file, [DOCUMENT, second, unlisted]) == [(DOCUMENT, [6, 3]), (second, [1])]


@pytest.mark.parametrize(
    ("rows", "header", "refusal"),
    [
        # "hi" starts at byte 4, but the line break before it, where its whitespace starts, is byte 3
        (["web_a,4"], "doc_id,start", "1 of the starts listed for web_a aren't .* the first at byte 4"),
        # inside a word, and the end of the text
        (["web_a,3", "web_a,8", "web_a,12"], "doc_id,start", "2 of the starts listed for web_a .* byte 8"),
        (["web_z,3"], "doc_id,start", "documents that aren't in the inputs: web_z"),
        (["web_a,3"], "doc_id,first", "needs the columns doc_id and start"),
    ],
)
def test_a_start_that_is_not_where_a_word_s_whitespace_starts_is_refused(
    tmp_path: Path, rows: list[str], header: str, refusal: str
) -> None:
    with pytest.raises(ValueError, match=refusal):
        sample_cache.read_cuts(write_cuts(tmp_path, rows, header), [DOCUMENT])


@pytest.mark.parametrize(
    ("samples", "new_tokens", "temperature"),
    [
        (0, 24, 1.0),
        (3, 0, 1.0),
        (3, MAX_MODEL_LEN - CONTEXT, 1.0),  # one more than a start token and the text before leave
        (3, 24, 0.0),  # greedy, which vLLM takes only one sample of
        (3, 24, 2.5),
    ],
)
def test_settings_the_window_or_vllm_cannot_take_are_refused(
    samples: int, new_tokens: int, temperature: float
) -> None:
    with pytest.raises(ValueError, match="Sampling takes 1 or more samples, 1 to 95 new tokens"):
        Sampling(samples=samples, new_tokens=new_tokens, temperature=temperature)


def test_the_settings_in_a_cache_key_say_everything_that_decides_a_sample() -> None:
    edge = Sampling(samples=1, new_tokens=MAX_MODEL_LEN - CONTEXT - 1, temperature=2)  # the most that fit
    sampler = "sampler 1, 4000 tokens before, 95 new, 1 samples, temperature 2.0, seed 0"
    assert edge.settings == f"{SCORING}; {sampler}"
