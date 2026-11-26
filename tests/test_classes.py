from math import sqrt

import pytest

from lesson7.classes import BankAccount, Point, Rectangle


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
def test_point_repr(x: float, y: float) -> None:
    p = Point(x, y)
    result = f"Point(x={x}, y={y})"
    assert str(p) == result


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


@pytest.mark.parametrize(
    ("ba", "deposit", "exp_balance"),
    [
        (BankAccount("Tony", 1000), 100, 1100),
        (BankAccount("Honey"), 100, 100),
        (BankAccount("Richy", 1000000), 10000000, 11000000),
    ],
)
def test_bank_account_deposit_ok(
    ba: BankAccount, deposit: float, exp_balance: float
) -> None:
    ba.deposit(deposit)
    assert ba.balance == exp_balance


def test_bank_account_deposit_with_exception() -> None:
    ba = BankAccount("Negative", 100.2)
    with pytest.raises(ValueError):
        ba.deposit(-100.1)


@pytest.mark.parametrize(
    ("ba", "withdraw", "exp_balance"),
    [
        (BankAccount("Tony", 1000), 100, 900),
        (BankAccount("Richy", 1000000), 1000000, 0),
        (BankAccount("Honey", 100.02), 100.01, 0.01),
        (BankAccount("Ronney", 0.01), 0.01, 0.0),
    ],
)
def test_bank_account_withdraw_ok(
    ba: BankAccount, withdraw: float, exp_balance: float
) -> None:
    ba.withdraw(withdraw)
    assert ba.balance == pytest.approx(exp_balance)


@pytest.mark.parametrize(
    ("ba", "withdraw"),
    [
        (BankAccount("Tony", 1000), -100),
        (BankAccount("Richy", 1000000), 10000000),
        (BankAccount("Honey", 100.001), 100.01),
        (BankAccount("Ronney", 0.00000001), 0.0000001),
    ],
)
def test_bank_account_withdraw_with_exception(ba: BankAccount, withdraw: float) -> None:
    with pytest.raises(ValueError):
        ba.withdraw(withdraw)


def test_bank_account_constructor_default_value() -> None:
    ba = BankAccount("Harry")
    assert ba.balance == 0.0


@pytest.mark.parametrize(
    ("owner", "balance"),
    [
        ("Hacker", -900),
        ("123", 1234),
        ("E", 123.45),
        ("", 1),
    ],
)
def test_bank_account_constructor_with_exception(owner: str, balance: float) -> None:
    with pytest.raises(ValueError):
        BankAccount(owner, balance)


@pytest.mark.parametrize(
    ("ba", "expected"),
    [
        (BankAccount("Tony", 1000), "BankAccount(owner='Tony', balance=1000)"),
        (
            BankAccount("Richy", 10000000000),
            "BankAccount(owner='Richy', balance=10000000000)",
        ),
        (BankAccount("Honey", 100.001), "BankAccount(owner='Honey', balance=100.001)"),
        (BankAccount("Ronney", 1e-08), "BankAccount(owner='Ronney', balance=1e-08)"),
    ],
)
def test_bank_account_repr(ba: BankAccount, expected: str):
    assert str(ba) == expected


@pytest.mark.parametrize(
    ("width", "height"),
    [
        (0, 0),
        (-1, 1),
        (1, -1),
        (-1, -1),
    ],
)
def test_rectangle_constructor_with_exception(width: float, height: float) -> None:
    with pytest.raises(ValueError):
        Rectangle(width, height)


@pytest.mark.parametrize(
    ("r", "expected"),
    [
        (Rectangle(1, 2), "Rectangle(width=1, height=2)"),
        (
            Rectangle(10000.0001, 223423432.1231232),
            "Rectangle(width=10000.0001, height=223423432.1231232)",
        ),
        (Rectangle(width=1e-10, height=2e-12), "Rectangle(width=1e-10, height=2e-12)"),
    ],
)
def test_rectangle_repr(r: Rectangle, expected: str):
    assert str(r) == expected


@pytest.mark.parametrize(
    ("r", "area"),
    [
        (Rectangle(2, 4), 8),
        (Rectangle(1, 1), 1),
        (Rectangle(1.0001, 1.00001), 1.000110001),
        (Rectangle(1e-10, 2e-10), 2e-20),
        (Rectangle(0.1, 0.1), 0.01),
    ],
)
def test_rectangle_area(r: Rectangle, area: float):
    assert r.area == pytest.approx(area)


@pytest.mark.parametrize(
    ("r", "perimeter"),
    [
        (Rectangle(2, 4), 12),
        (Rectangle(1, 1), 4),
        (Rectangle(1.0001, 1.00001), 4.00022),
        (Rectangle(1e-10, 2e-10), 6e-10),
        (Rectangle(0.1, 0.1), 0.4),
    ],
)
def test_rectangle_perimeter(r: Rectangle, perimeter: float):
    assert r.perimeter == pytest.approx(perimeter)


def test_rectangle_returns_not_implemented_for_other_type() -> None:
    assert Rectangle(1, 2).__eq__(object()) is NotImplemented


@pytest.mark.parametrize(
    ("r1", "r2"),
    [
        (Rectangle(1, 2), Rectangle(2, 3)),
        (Rectangle(0.000000001, 0.000000002), Rectangle(0.0000000010, 0.0000000002)),
        (Rectangle(2, 2), Rectangle(3, 3)),
    ],
)
def test_rectangle_eq_fallback_to_false(r1: Rectangle, r2: Rectangle):
    assert (r1 == r2) is False
    assert (r1 != r2) is True


@pytest.mark.parametrize(
    ("r1", "r2"),
    [
        (Rectangle(1, 2), Rectangle(2, 1)),
        (Rectangle(0.000000001, 0.000000002), Rectangle(0.000000002, 0.000000001)),
        (Rectangle(2.5, 2.5), Rectangle(2.5, 2.5)),
    ],
)
def test_rectangle_eq_ok(r1: Rectangle, r2: Rectangle):
    assert (r1 == r2) is True
    assert (r1 != r2) is False
