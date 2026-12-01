from dataclasses import FrozenInstanceError

import pytest

from lesson8.dataclasses_tasks import Book, Product


@pytest.mark.parametrize(
    ("b", "expected"),
    [
        (
            Book(
                "Being and Nothingness",
                "Jean-Paul Sartr",
                1943,
                ["philosophy", "freedom", "existentional"],
            ),
            "Being and Nothingness — Jean-Paul Sartr (1943)",
        ),
        (
            Book(
                "The Myth of Sisyphus",
                "Albert Camus",
                1942,
                ["absurd", "existentional"],
            ),
            "The Myth of Sisyphus — Albert Camus (1942)",
        ),
    ],
)
def test_book_summary(b: Book, expected: str) -> None:
    assert b.summary() == expected


@pytest.mark.parametrize(
    ("b1", "b2"),
    [
        (
            Book(
                "Being and Nothingness",
                "Jean-Paul Sartr",
                1943,
                ["philosophy", "freedom", "existentional"],
            ),
            Book(
                "Being and Nothingness",
                "Jean-Paul Sartr",
                1943,
                ["philosophy", "freedom", "existentional"],
            ),
        ),
        (
            Book(
                "The Myth of Sisyphus",
                "Albert Camus",
                1942,
                ["existentional", "absurd"],
            ),
            Book(
                "The Myth of Sisyphus",
                "Albert Camus",
                1942,
                ["existentional", "absurd"],
            ),
        ),
    ],
)
def test_book_eq_ok(b1: Book, b2: Book) -> None:
    assert (b1 == b2) is True
    assert (b2 != b1) is False


@pytest.mark.parametrize(
    ("b1", "b2"),
    [
        (
            Book(
                "Being and Nothingness",
                "Jean-Paul Sartr",
                1943,
                ["philosophy", "freedom", "existentional"],
            ),
            Book(
                "Being and Nothingness",
                "Jean-Paul Sartr",
                1943,
                ["philosophy", "existentional"],
            ),
        ),
        (
            Book(
                "The Myth of Sisyphus",
                "Albert Camus",
                1942,
                ["absurd", "existentional"],
            ),
            Book("The Myth of Sisyphus", "Albert Camus", 1942, []),
        ),
    ],
)
def test_book_eq_fallback_false(b1: Book, b2: Book) -> None:
    assert (b1 == b2) is False
    assert (b2 != b1) is True


def test_book_filling_list() -> None:
    b = Book("a", "b", 2222)
    assert b.tags == []

    b.tags.append("z")
    assert b.tags == ["z"]


def test_book_tags_isolation() -> None:
    b1 = Book("a", "b", 2000)
    b2 = Book("c", "d", 2000)
    b1.tags.append("c")
    assert b2.tags == []


def test_book_repr() -> None:
    b = Book("a", "b", 2000)
    assert repr(b) == "Book(title='a', author='b', year=2000, tags=[])"
    b.tags.append("xxx")
    assert repr(b) == "Book(title='a', author='b', year=2000, tags=['xxx'])"


@pytest.mark.parametrize(
    ("p", "expected"),
    [
        (Product("a", 1.0), 1.0),
        (Product("b", 2.0, 2), 4.0),
        (Product("b", 3.01, 100), 301.0),
    ],
)
def test_product_total(p: Product, expected: float) -> None:
    assert p.total == expected


def test_product_change_frozen_item() -> None:
    p = Product("a", 0.1)
    with pytest.raises(FrozenInstanceError):
        p.quantity = 2


def test_product_repr() -> None:
    p = Product("a", 2.0, 3)
    assert repr(p) == "Product(name='a', price=2.0, quantity=3)"
