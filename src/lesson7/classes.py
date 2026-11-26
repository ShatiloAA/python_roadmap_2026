from math import sqrt


class Point:
    def __init__(self, x: float, y: float) -> None:
        self.x: float = x
        self.y: float = y

    def __repr__(self) -> str:
        return f"Point(x={self.x}, y={self.y})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def distance_to(self, other: "Point") -> float:
        return sqrt(pow(other.x - self.x, 2) + (pow(other.y - self.y, 2)))

    @property
    def magnitude(self) -> float:
        return sqrt(self.x**2 + self.y**2)


class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        if balance >= 0.0 and len(owner) > 1 and owner.isalpha():
            self._balance: float = balance
            self.owner: str = owner
        else:
            raise ValueError

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError

        self._balance = self.balance + amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0 or amount > self.balance:
            raise ValueError

        self._balance = self.balance - amount

    def __repr__(self) -> str:
        return f"BankAccount(owner='{self.owner}', balance={self.balance})"


class Rectangle:
    def __init__(self, width: float, height: float) -> None:
        if width <= 0 or height <= 0:
            raise ValueError

        self.width = width
        self.height = height

    @property
    def area(self) -> float:
        return self.height * self.width

    @property
    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Rectangle):
            return NotImplemented

        return self.area == other.area and self.perimeter == other.perimeter

    def __repr__(self) -> str:
        return f"Rectangle(width={self.width}, height={self.height})"
