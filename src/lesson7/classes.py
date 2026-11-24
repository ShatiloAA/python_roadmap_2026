from math import sqrt


class Point:
    x: float
    y: float

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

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
    owner: str
    _balance: float

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError

        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self.balance:
            raise ValueError

        self._balance -= amount
