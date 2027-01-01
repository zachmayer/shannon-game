import json
import re

import pytest
from stand_ins import post

from shannon_game import page
from shannon_game.questions import Question
from shannon_game.samples import Sample


def test_an_article_links_each_phrase_to_its_candidates_and_the_post_to_the_original() -> None:
    text = "# A post\n\nOne **two three** four, “five” or six.\n"
    three = Question("doc_a", text.index(" three"), ("three** four,",))  # a phrase that crosses a tag
    fives = Question("doc_a", text.index(" “five"), ("'five' or",))
    first, second = (
        f'<a class="phrase" data-n="{number}" href="#doc_a/continuations/{number}">' for number in (1, 2)
    )
    assert page.article(post("doc_a", text), [three, fives]) == (
        "<h1>A post</h1>\n"
        '<p class="muted">By Zvi Mowshowitz, November 17, 2026, on '
        '<a href="https://thezvi.substack.com/">Don&rsquo;t Worry About the Vase</a> '
        '(<a href="https://example.com/doc_a">original post</a>)</p>\n'
        f"<p>One <strong>two {first}<sup>1</sup>three</a></strong>{first} four,</a> "
        f"{second}<sup>2</sup>“five” or</a> six.</p>\n"
    )


def test_an_emoji_or_struck_text_by_itself_is_text() -> None:
    article = page.article(post("doc_a", "# A post\n\n*🫡* ~~no~~ yes\n"), [])
    assert article.endswith("<p><em>🫡</em> <s>no</s> yes</p>\n")


def test_a_lead_is_the_end_of_the_passage_from_a_words_start_without_quote_marks() -> None:
    end = "x" * 272  # the 300 characters before the phrase start partway through "and"
    text = "word " * 200 + f"\n\n> and nested\n>\n>\n>\n> > ones\n\nthen plain {end} real phrase"
    assert page.lead(text, text.index(" real")) == f"nested\n\nones\n\nthen plain {end}"


def test_a_log_probability_is_that_of_the_sample_the_candidate_came_from() -> None:
    samples = [
        Sample("Math 2024", ",", -4.5),  # no candidate: no space before it
        Sample(" Math 2024", " Challenge", -3.31),
        Sample(" Math 2025", " v", -5.0),
    ]
    question = Question("doc_a", 0, ("real", "Math 2024", "Math 2025", "random"))
    assert page.logprobs(question, samples) == [-3.3, -5.0]


def test_a_post_without_samples_says_how_to_get_them() -> None:
    with pytest.raises(ValueError, match="make samples"):
        page.about(post("doc_a", "# A post"), [Question("doc_a", 0, ())], {})


def test_the_posts_cannot_end_their_script_element() -> None:
    posts = [{"prompt": "</script><!-- <script> “é”"}]
    (held,) = re.findall('id="posts">(.*?)</script>', page.html(posts), re.DOTALL)
    assert json.loads(held) == posts
