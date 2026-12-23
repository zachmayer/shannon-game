"""Where a chart's labels go: each beside its point, on no marker and no other label, by trying every place
around the point and keeping the best. All of it is in pixels."""

from dataclasses import dataclass

import numpy as np
from matplotlib.transforms import Bbox

ANGLES = np.linspace(0, 2 * np.pi, 32, endpoint=False)
DISTANCES = np.arange(4.0, 200.0, 6.0)  # from the point to the label's nearest edge
PASSES = 20  # at most: labels stop moving after a few
STEPS = 24  # the points that stand for a leader, the line from a point to its label
PAD = 3.0  # kept clear around a label
# What a place costs, where a pixel from the point costs 1
BLOCKED = 1e5  # on a marker, on another label or outside the frame
CROSSED = 300.0  # a leader through another label, or across its leader
WRONG_SIDE = 25.0  # opposite the side the label should be on
ON_LINE = 6.0  # for each pixel or so of line under the label
OVER_MARKER = 15.0  # for each of a leader's points on a marker


@dataclass(frozen=True)
class Label:
    size: tuple[float, float]  # width and height
    point: tuple[float, float]  # what it names
    side: tuple[float, float]  # the direction it would best lie in: (-1, 1) is up and left


@dataclass(frozen=True)
class Places:
    """The places one label could go, a row each."""

    boxes: np.ndarray  # left, bottom, right, top
    leaders: np.ndarray  # STEPS points, from the point to the label's nearest edge
    cost: np.ndarray  # before the other labels are counted


def inside(points: np.ndarray, boxes: np.ndarray) -> np.ndarray:
    """Whether each point is in each box: the points' shape, then a column per box."""
    x, y = points[..., None, 0], points[..., None, 1]
    return (x > boxes[:, 0]) & (x < boxes[:, 2]) & (y > boxes[:, 1]) & (y < boxes[:, 3])


def overlapping(boxes: np.ndarray, others: np.ndarray) -> np.ndarray:
    """Whether each box overlaps each of the others: a row per box, a column per other."""
    low = np.maximum(boxes[:, None, :2], others[None, :, :2])
    high = np.minimum(boxes[:, None, 2:], others[None, :, 2:])
    return np.all(low < high, axis=2)


def crossing(leaders: np.ndarray, other: np.ndarray) -> np.ndarray:
    """Whether each leader crosses the other, by which side of each the other's ends are on."""

    def turn(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> np.ndarray:
        left, right = b - a, c - a
        return np.sign(left[..., 0] * right[..., 1] - left[..., 1] * right[..., 0])

    start, end = leaders[:, 0], leaders[:, -1]
    return (turn(start, end, other[0]) * turn(start, end, other[-1]) < 0) & (
        turn(other[0], other[-1], start) * turn(other[0], other[-1], end) < 0
    )


def places(label: Label, taken: np.ndarray, lines: np.ndarray, frame: Bbox) -> Places:
    """Every place for the label, with what the markers and lines make it cost."""
    distance, angle = (grid.ravel() for grid in np.meshgrid(DISTANCES, ANGLES))
    way = np.column_stack([np.cos(angle), np.sin(angle)])
    point, half = np.array(label.point), np.array(label.size) / 2
    centre = point + way * (distance[:, None] + half)
    boxes = np.hstack([centre - half, centre + half])
    ends = np.clip(point, boxes[:, :2], boxes[:, 2:])
    leaders = point + np.linspace(0, 1, STEPS)[None, :, None] * (ends - point)[:, None, :]
    padded = boxes + PAD * np.array([-1, -1, 1, 1])
    outside = (boxes[:, :2] < frame.min).any(axis=1) | (boxes[:, 2:] > frame.max).any(axis=1)
    side = np.array(label.side) / np.hypot(*label.side)
    cost = (
        np.hypot(*(ends - point).T)
        + BLOCKED * (outside + overlapping(padded, taken).sum(axis=1))
        + ON_LINE * inside(lines, boxes).sum(axis=0)
        + OVER_MARKER * inside(leaders, taken).sum(axis=(1, 2))
        + WRONG_SIDE * (1 - way @ side) / 2
    )
    return Places(boxes, leaders, cost)


def place(labels: list[Label], taken: list[Bbox], lines: np.ndarray, frame: Bbox) -> list[Bbox]:
    """Each label's box, inside the frame and clear of the boxes taken, of the lines (points along them) where
    it can be, and of the other labels. Each label in turn moves to its best place given where the others are,
    until none moves. The same labels get the same boxes every time."""
    extents = np.array([box.extents for box in taken]).reshape(-1, 4)
    choices = [places(label, extents, lines, frame) for label in labels]
    chosen: dict[int, int] = {}
    for _ in range(PASSES):
        before = dict(chosen)
        for at, choice in enumerate(choices):
            cost = choice.cost.copy()
            for other, spot in chosen.items():
                if other != at:
                    box, leader = choices[other].boxes[spot], choices[other].leaders[spot]
                    padded = box + PAD * np.array([-1, -1, 1, 1])
                    cost += BLOCKED * overlapping(choice.boxes, padded[None])[:, 0]
                    through = inside(choice.leaders, box[None]).any(axis=(1, 2))
                    under = inside(leader, choice.boxes).any(axis=0)
                    cost += CROSSED * (through + under + crossing(choice.leaders, leader))
            chosen[at] = int(cost.argmin())
        if chosen == before:
            break
    return [Bbox.from_extents(*choices[at].boxes[chosen[at]]) for at in range(len(labels))]
