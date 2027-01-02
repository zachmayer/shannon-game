from datetime import UTC, datetime
from pathlib import Path

import pytest

from shannon_game import month
from shannon_game.month import Document


def test_a_document_is_its_files_text_without_its_front_matter_or_links(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    month.DOCUMENTS.mkdir(parents=True)
    front = "---\nurl: https://a.io/b: c\npublished: 2026-11-05T09:30:00+00:00\nauthors: A\n---\n\n"
    (month.DOCUMENTS / "doc_a.md").write_text(f"{front}# A\n\nOne [link](https://b.io).\n\n---\n\nMore.\n")
    published = datetime(2026, 11, 5, 9, 30, tzinfo=UTC)
    text = "# A\n\nOne link.\n\n---\n\nMore.\n"
    assert month.documents() == {"doc_a": Document("doc_a", "https://a.io/b: c", published, text, "A")}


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
