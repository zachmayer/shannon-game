import json
from http import HTTPStatus

import pytest
from starlette.testclient import TestClient

from shannon_game.paid import gemma
from shannon_game.samples import Cuts, Sample


def continuations(documents: list[Cuts]) -> list[list[list[Sample]]]:
    """In place of Gemma: at each cut, a sample that says where it is."""
    return [[[Sample(f" at {cut} of {text[:5]}", " and", -1.0)] for cut in cuts] for text, cuts in documents]


CLIENT = TestClient(gemma.make_app(continuations))


def test_gemma_writes_after_the_end_of_each_window_in_order() -> None:
    response = CLIENT.post("/sample", json={"windows": ["first text", "second, longer text"]})
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "samples": [
            [{"phrase": " at 10 of first", "after": " and", "logprob": -1.0}],
            [{"phrase": " at 19 of secon", "after": " and", "logprob": -1.0}],
        ]
    }


@pytest.mark.parametrize(
    "body",
    [
        {"windows": []},
        {"windows": ["text"] * (gemma.MOST_WINDOWS + 1)},
        {"windows": ["x" * (gemma.MOST_WINDOW + 1)]},
        {"windows": [""]},
        {"windows": [1]},
        {"windows": "text"},
        {"windows": ["text"], "more": 1},
        ["text"],
    ],
)
def test_anything_else_is_refused(body: object) -> None:
    assert CLIENT.post("/sample", content=json.dumps(body)).status_code == HTTPStatus.BAD_REQUEST


def test_a_body_that_isnt_json_or_doesnt_say_its_length_is_refused() -> None:
    assert CLIENT.post("/sample", content=b"{not json").status_code == HTTPStatus.BAD_REQUEST
    assert (
        CLIENT.post("/sample", content=iter([b'{"windows": ["text"]}'])).status_code
        == HTTPStatus.LENGTH_REQUIRED
    )
