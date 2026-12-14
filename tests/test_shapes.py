import pytest

from lesson9.shapes import Circle, Rectangle, Shape, Square, total_area


def test_cicle_fallback_value_error() -> None:
    with pytest.raises(ValueError):
        Circle(0)


@pytest.mark.parametrize(
    ("c", "expected"),
    [
        (Circle(1.0001), 3.1422210035364375),
        (Circle(100000000000), 3.141592653589793e22),
        (Circle(0.0000000000001), 3.1415926535897934e-26),
    ],
)
def test_circle_area(c: Circle, expected: float) -> None:
    assert c.area() == pytest.approx(expected)


@pytest.mark.parametrize(
    ("c", "expected"),
    [
        (Circle(1.0001), 6.283813625710304),
        (Circle(100000000000), 628318530717.9586),
        (Circle(0.0000000000001), 6.283185307179586e-13),
    ],
)
def test_circle_circumference(c: Circle, expected: float) -> None:
    assert c.circumference() == pytest.approx(expected)


def test_rectangle_fallback_value_error() -> None:
    with pytest.raises(ValueError):
        Rectangle(0, -1)


@pytest.mark.parametrize(
    ("r", "expected"),
    [
        (Rectangle(1.0001, 1.00001), 1.0001100010000001),
        (Rectangle(100000000000, 100000000000), 10000000000000000000000),
        (Rectangle(0.0000000000001, 0.0000000000002), 2e-26),
    ],
)
def test_rectangle_area(r: Rectangle, expected: float) -> None:
    assert r.area() == pytest.approx(expected)


@pytest.mark.parametrize(
    ("r", "expected"),
    [
        (Rectangle(1.0001, 1.00001), 4.0002200000000006),
        (Rectangle(100000000000, 100000000000), 400000000000),
        (Rectangle(0.0000000000001, 0.0000000000002), 4e-26),
    ],
)
def test_rectangle_perimeter(r: Rectangle, expected: float) -> None:
    assert r.perimeter() == pytest.approx(expected)


def test_square_fallback_value_error() -> None:
    with pytest.raises(ValueError):
        Square(-1)


@pytest.mark.parametrize(
    ("s", "expected"),
    [
        (Square(1.0001), 1.00020001),
        (Square(100000000000), 10000000000000000000000),
        (Square(0.0000000000001), 1e-26),
    ],
)
def test_square_area(s: Square, expected: float) -> None:
    assert s.area() == pytest.approx(expected)


@pytest.mark.parametrize(
    ("s", "expected"),
    [
        (Square(1.0001), 4.0004),
        (Square(100000000000), 400000000000),
        (Square(0.0000000000001), 4e-13),
    ],
)
def test_square_perimeter(s: Square, expected: float) -> None:
    assert s.perimeter() == pytest.approx(expected)


@pytest.mark.parametrize(
    ("shapes", "expected"),
    [
        ([Square(1.0001), Square(1.0001), Square(1.0001)], 3.0006000299999998),
        (
            [Square(10), Rectangle(0.000000001, 0.000000002), Circle(100.000001)],
            31515.927164216464,
        ),
    ],
)
def test_total_area(shapes: list[Shape], expected: float) -> None:
    assert total_area(shapes) == pytest.approx(expected)


def test_parentess() -> None:
    assert isinstance(Square(2), Rectangle)


@pytest.mark.parametrize(
    ("s", "expected"),
    [
        (Circle(1), "Circle с площадью 3.14"),
        (Rectangle(1.01, 2.02), "Rectangle с площадью 2.04"),
        (Square(1.001), "Square с площадью 1.00"),
    ],
)
def test_describe(s: Shape, expected: str) -> None:
    assert s.describe() == expected
