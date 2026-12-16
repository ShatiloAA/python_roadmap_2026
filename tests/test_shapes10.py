import pytest

from lesson10.shapes import (
    Button,
    Circle,
    Drawable,
    Label,
    Rectangle,
    Shape,
    count_drawable,
    render,
    total_area,
)


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([Button("OK"), Label("Yo")], ["[OK]", "<Yo>"]),
        ([Button("Decline"), Label("Whazzup")], ["[Decline]", "<Whazzup>"]),
        ([Button("Next"), Label("Skirt")], ["[Next]", "<Skirt>"]),
    ],
)
def test_render(items: list[Drawable], expected: list[str]) -> None:
    assert render(items) == expected


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([Button("OK"), Label("Yo"), object()], 2),
        ([Button("Decline"), object(), Label("Whazzup")], 2),
        ([object(), Button("Next"), Label("Skirt")], 2),
        ([object(), Button("Next"), object()], 1),
        ([12, Button("Next"), Label("Yo")], 2),
    ],
)
def test_count_drawable(items: list[object], expected: int) -> None:
    assert count_drawable(items) == expected


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([Rectangle(1, 2), Circle(1)], 5.141592653589793),
        ([Circle(1), Circle(2)], 15.707963267948966),
        (
            [Rectangle(0.00001, 0.00002), Rectangle(100.00001, 200.00002)],
            20000.0040000004,
        ),
        ([], 0.0),
    ],
)
def test_total_area(items: list[Shape], expected: float) -> None:
    assert total_area(items) == pytest.approx(expected)


def test_incomplete_subclass_raises_type_error() -> None:
    class IncompleteShape(Shape):
        pass

    with pytest.raises(TypeError):
        IncompleteShape()  # pyright: ignore[reportAbstractUsage]


def test_create_shape_class_raises_type_error() -> None:
    with pytest.raises(TypeError):
        Shape()  # pyright: ignore[reportAbstractUsage]


def test_circle_fallback_value_error() -> None:
    with pytest.raises(ValueError):
        Circle(0)


def test_rectangle_fallback_value_error() -> None:
    with pytest.raises(ValueError):
        Rectangle(0, -1)
