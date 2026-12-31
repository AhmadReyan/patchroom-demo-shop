"""The products the shop sells."""

from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from decimal import Decimal

from shop.errors import UnknownProduct


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: Decimal
    category: str
    weight_grams: int

    def __post_init__(self) -> None:
        if self.price < 0:
            raise ValueError(f"{self.sku}: price cannot be negative")
        if self.weight_grams < 0:
            raise ValueError(f"{self.sku}: weight cannot be negative")


class Catalogue:
    """Products indexed by SKU."""

    def __init__(self, products: Iterable[Product] = ()) -> None:
        self._products: dict[str, Product] = {}
        for product in products:
            self.add(product)

    def add(self, product: Product) -> None:
        if product.sku in self._products:
            raise ValueError(f"duplicate SKU: {product.sku}")
        self._products[product.sku] = product

    def get(self, sku: str) -> Product:
        try:
            return self._products[sku]
        except KeyError:
            raise UnknownProduct(f"no product with SKU {sku!r}") from None

    def in_category(self, category: str) -> list[Product]:
        matches = (p for p in self if p.category == category)
        return sorted(matches, key=lambda p: p.name)

    def search(self, text: str) -> list[Product]:
        """Products whose name contains the text, ignoring case."""
        needle = text.strip().casefold()
        return [p for p in self if needle in p.name.casefold()]

    def __iter__(self) -> Iterator[Product]:
        return iter(self._products.values())

    def __len__(self) -> int:
        return len(self._products)


def default_catalogue() -> Catalogue:
    """The catalogue the shop launches with."""
    rows = [
        ("KB-001", "Mechanical Keyboard", "60.00", "peripherals", 900),
        ("MS-001", "Wireless Mouse", "25.00", "peripherals", 120),
        ("HS-001", "Over-Ear Headset", "79.00", "audio", 340),
        ("SP-001", "Desktop Speakers", "45.00", "audio", 1800),
        ("MN-001", "27-inch Monitor", "229.00", "displays", 5400),
        ("WC-001", "HD Webcam", "39.00", "peripherals", 180),
        ("CB-001", "USB-C Cable", "9.50", "accessories", 60),
        ("DM-001", "Desk Mat", "18.00", "accessories", 450),
        ("ST-001", "Laptop Stand", "34.00", "accessories", 1100),
        ("HB-001", "7-Port USB Hub", "29.50", "accessories", 250),
    ]
    return Catalogue(
        Product(sku, name, Decimal(price), category, weight)
        for sku, name, price, category, weight in rows
    )
