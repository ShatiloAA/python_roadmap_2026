from abc import ABC, abstractmethod
from math import pi
from typing import Protocol, runtime_checkable


@runtime_checkable
class Drawable(Protocol):
    def draw(self) -> str: ...


class Button:
    def __init__(self, title: str) -> None:
        self.title = title

    def draw(self) -> str:
        return f"[{self.title}]"


class Label:
    def __init__(self, title: str) -> None:
        self.title = title

    def draw(self) -> str:
        return f"<{self.title}>"


def render(items: list[Drawable]) -> list[str]:
    return [i.draw() for i in items]


def count_drawable(items: list[object]) -> int:
    return sum(isinstance(i, Drawable) for i in items)


class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        if width <= 0 or height <= 0:
            raise ValueError

        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        if radius <= 0:
            raise ValueError

        self.radius = radius

    def area(self) -> float:
        return pi * self.radius**2


def total_area(shapes: list[Shape]) -> float:
    return sum(s.area() for s in shapes)
