from math import sqrt

import pytest

from lesson7.classes import Point


@pytest.mark.parametrize(
    ("p1", "p2"),
    [
        (Point(1, 2), Point(1, 2)),
        (Point(1.0, 2.0), Point(1.0, 2.0)),
        (Point(-1.0, 2.0), Point(-1.0, 2.0)),
        (Point(0, 0), Point(0, 0)),
    ],
)
def test_point_eq_ok(p1: Point, p2: Point) -> None:
    assert p1 == p2


@pytest.mark.parametrize(
    ("p", "obj"),
    [
        (Point(1, 2), object()),
        (Point(1.0, 2.0), Point(1.0, -2.0)),
        (Point(-1.0, 2.0), Point(2.0, -1.0)),
    ],
)
def test_point_eq_fallback_to_fasle(p: Point, obj: object) -> None:
    assert (p == obj) is False
    assert (p != obj) is True


def test_point_eq_returns_not_implemented_for_other_type() -> None:
    assert Point(1, 2).__eq__(object()) is NotImplemented


@pytest.mark.parametrize(
    ("x", "y"),
    [
        (1, 2),
        (-1, -2),
        (1.0, 2.0),
        (0.0, -2.0),
    ],
)
def test_poit_repr(x: float, y: float) -> None:
    p = Point(x, y)
    result = f"Point(x={x}, y={y})"
    assert p.__repr__() == result


@pytest.mark.parametrize(
    ("p1", "p2", "expected"),
    [
        (Point(1, 2), Point(1, 2), 0),
        (Point(-1, -2), Point(-1, -2), 0),
        (Point(-1, 2), Point(-1, 2), 0),
        (Point(1, -2), Point(1, -2), 0),
        (Point(1, 2), Point(3, 4), 2.82),
        (Point(100, 2000), Point(30000, 40000), 48352.97),
    ],
)
def test_point_distant_to(p1: Point, p2: Point, expected: float) -> None:
    assert p1.distance_to(p2) == pytest.approx(expected, abs=0.01)


@pytest.mark.parametrize(
    ("x", "y"),
    [
        (1, 2),
        (-1, -2),
        (1.0, 2.0),
        (0.0, -2.0),
    ],
)
def test_point_magnitude(x: float, y: float) -> None:
    p = Point(x, y)
    expected: float = x**2 + y**2
    assert p.magnitude == sqrt(expected)
