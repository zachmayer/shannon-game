"""docs/index.html, the page that walks through the benchmark: every post with its phrases marked, each
phrase's ten candidates and prompt, and a box that scores a model's answer. page.html is the page without its
posts."""

import json
import re
from html import escape
from pathlib import Path
from typing import Any

from markdown_it import MarkdownIt

from shannon_game.answers.engine import passage, prompt
from shannon_game.month import Document, OpenModel
from shannon_game.phrases import whole_words
from shannon_game.questions import Question, by_document, normalized
from shannon_game.samples import Sample, cache

TEMPLATE = Path(__file__).with_name("page.html")
PAGE = Path("docs/index.html")
LEAD = 300  # characters of the passage shown above a question's candidates
# What marks a phrase while its post is Markdown: a private-use character for its number, and END after it.
NUMBER, END = 0xE000, chr(0xE100)
MARKS = f"{chr(NUMBER)}-{END}"
PIECE = re.compile(f"<[^>]*>|[{MARKS}]|[^<{MARKS}]+")  # of a post's HTML: a tag, a mark or text


def write(documents: dict[str, Document], questions: list[Question], model: OpenModel) -> None:
    """The page, with candidates by the open model, the newest post first."""
    asked = by_document(questions)
    newest = sorted((documents[doc_id] for doc_id in asked), key=lambda post: post.published, reverse=True)
    posts = [about(post, asked[post.doc_id], cache.cached(post, model)) for post in newest]
    PAGE.parent.mkdir(parents=True, exist_ok=True)
    PAGE.write_text(html(posts), encoding="utf-8")


def html(posts: list[dict[str, Any]]) -> str:
    """The page with these posts in it, as JSON that can't end the script element it is in."""
    data = json.dumps(posts, ensure_ascii=False).replace("<", "\\u003c")
    return TEMPLATE.read_text(encoding="utf-8").replace("{{posts}}", data)


def about(post: Document, questions: list[Question], samples: dict[int, list[Sample]]) -> dict[str, Any]:
    """What the page holds about a post and its questions, with the open model's samples at each."""
    if any(question.cut not in samples for question in questions):
        msg = f"No current samples of {post.doc_id}: make samples"
        raise ValueError(msg)
    return {
        "slug": slug(post),
        "title": post.text.partition("\n")[0].removeprefix("# "),
        "article": article(post, questions),
        "questions": [
            {
                "lead": lead(post.text, question.cut),
                "official": question.official,
                "logprobs": logprobs(question, samples[question.cut]),
                "prompt": prompt(question, post.text),
            }
            for question in questions
        ],
    }


def slug(post: Document) -> str:
    """The post's name in the page's addresses: the end of its own address."""
    return post.url.rpartition("/")[2]


def article(post: Document, questions: list[Question]) -> str:
    """The post as HTML, with its byline, each phrase numbered and linked to its candidates."""
    text, marked, at = post.text, "", 0
    for number, question in enumerate(questions, start=1):
        start, stop = question.cut + 1, real_stop(text, question)  # the space before a phrase isn't marked
        marked += text[at:start] + chr(NUMBER + number) + text[start:stop] + END
        at = stop
    markdown = MarkdownIt("commonmark", {"html": False}).enable(["table", "strikethrough"])
    rendered = markdown.render(marked + text[at:])
    pieces, number, label = [], 0, ""
    for piece in PIECE.findall(rendered):
        if piece == END:
            number = 0
        elif len(piece) == 1 and chr(NUMBER) < piece < END:  # an emoji's code is higher
            number = ord(piece) - NUMBER
            label = f"<sup>{number}</sup>"
        elif number and not piece.startswith("<"):  # only text is linked: a phrase may cross a tag
            address = f"#{slug(post)}/continuations/{number}"
            pieces.append(f'<a class="phrase" data-n="{number}" href="{address}">{label}{piece}</a>')
            label = ""
        else:
            pieces.append(piece)
    date = f"{post.published:%B} {post.published.day}, {post.published.year}"
    byline = (
        f"By {escape(post.authors.replace(', ', ' and '))}, {date}, on "
        '<a href="https://thezvi.substack.com/">Don&rsquo;t Worry About the Vase</a> '
        f'(<a href="{escape(post.url)}">original post</a>)'
    )
    return "".join(pieces).replace("</h1>", f'</h1>\n<p class="muted">{byline}</p>', 1)


def real_stop(text: str, question: Question) -> int:
    """Where the question's real phrase stops in the text: a space or a line's end."""
    return next(
        space.start()
        for space in re.compile(r"\s").finditer(text, question.cut + 1)
        if normalized(text[question.cut : space.start()]) == question.official[0]
    )


def lead(text: str, cut: int) -> str:
    """The end of the passage before the cut, from a word's start, without Markdown's quote marks."""
    unquoted = re.sub(r"(?m)^(> ?)+", "", passage(text, cut))
    return re.sub(r"^\S*\s+", "", re.sub(r"\n{3,}", "\n\n", unquoted).rstrip()[-LEAD:])


def logprobs(question: Question, samples: list[Sample]) -> list[float]:
    """The open model's log-probability of each candidate it wrote, in the official order."""
    drawn = {
        normalized(sample.phrase): sample.logprob
        for sample in reversed(samples)  # so that of two alike, the first is kept
        if whole_words(sample.phrase, sample.after)
    }
    return [round(drawn[candidate], 1) for candidate in question.official[1:-1]]
