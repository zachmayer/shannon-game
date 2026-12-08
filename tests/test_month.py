from dataclasses import replace
from pathlib import Path

import pytest
from stand_ins import OPEN_MODEL

from shannon_game import month


def test_the_best_open_model_has_the_top_score_on_everything_is_tokens(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    big = replace(OPEN_MODEL, name="big")
    monkeypatch.setattr(month, "open_models", lambda: [OPEN_MODEL, big])
    month.OPEN_SCORES.parent.mkdir(parents=True)
    month.OPEN_SCORES.write_text("model,score,size_gb\ntiny,0.8711106,1.0\nbig,0.8711107,60.0\n")
    assert month.best_open_model() is big


def test_a_links_text_is_kept_and_its_address_and_brackets_go() -> None:
    text = (
        "Naïve [Zoë Q](https://x.com/zoë/status/1859302934) said [wiki](https://a.io/A_(b)), "
        "<https://example.com/a_(b)>(not a link), [sic] (aside) and https://bare.example/x."
    )
    assert month.without_links(text) == (
        "Naïve Zoë Q said wiki, (not a link), [sic] (aside) and https://bare.example/x."
    )


def test_a_links_text_may_hold_brackets_and_a_line_break_and_never_a_blank_line() -> None:
    text = "[a [b] c](https://x.com/1) and [two\nlines](https://x.com/2), [left\n\nopen](https://x.com/3)"
    assert month.without_links(text) == "a [b] c and two\nlines, [left\n\nopen](https://x.com/3)"
