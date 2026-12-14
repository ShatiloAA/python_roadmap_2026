from math import fsum, pi


class Shape:
    def area(self):
        raise NotImplementedError

    def describe(self) -> str:
        return f"{type(self).__name__} с площадью {self.area():.2f}"


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        if width <= 0 or height <= 0:
            raise ValueError

        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        if radius <= 0:
            raise ValueError

        self.radius = radius

    def area(self) -> float:
        return pi * self.radius**2

    def circumference(self) -> float:
        return 2 * pi * self.radius


class Square(Rectangle):
    def __init__(self, side: float) -> None:
        super().__init__(side, side)


def total_area(shapes: list[Shape]) -> float:
    return fsum(s.area() for s in shapes)
