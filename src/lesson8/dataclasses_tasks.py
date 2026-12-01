from dataclasses import dataclass, field


@dataclass
class Book:
    title: str
    author: str
    year: int
    tags: list[str] = field(default_factory=list)

    def summary(self) -> str:
        return f"{self.title} — {self.author} ({self.year})"


@dataclass(frozen=True, slots=True)
class Product:
    name: str
    price: float
    quantity: int = 1

    @property
    def total(self) -> float:
        return self.price * self.quantity
