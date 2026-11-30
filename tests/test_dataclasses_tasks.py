import pytest

from lesson8.dataclasses_tasks import Book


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
            "Being and Nothingness - Jean-Paul Sartr (1943)",
        ),
        (
            Book(
                "The Myth of Sisyphus",
                "Albert Camus",
                1942,
                ["absurd", "existentional"],
            ),
            "The Myth of Sisyphus - Albert Camus (1942)",
        ),
    ],
)
def test_book_summary(b: Book, expected: str) -> None:
    print(b.summary)
    print(expected)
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
