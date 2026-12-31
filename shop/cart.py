"""A customer's cart."""

from collections.abc import Iterator
from dataclasses import dataclass
from decimal import Decimal

from shop.catalogue import Catalogue, Product
from shop.errors import InvalidQuantity, UnknownProduct
from shop.money import ZERO, to_money


@dataclass(frozen=True)
class CartLine:
    product: Product
    quantity: int

    @property
    def line_total(self) -> Decimal:
        return to_money(self.product.price * self.quantity)


def _check_quantity(quantity: int, minimum: int) -> None:
    if not isinstance(quantity, int) or quantity < minimum:
        raise InvalidQuantity(f"quantity must be a whole number >= {minimum}")


class Cart:
    """Lines of products, at most one line per SKU."""

    def __init__(self, catalogue: Catalogue) -> None:
        self._catalogue = catalogue
        self._quantities: dict[str, int] = {}

    def add(self, sku: str, quantity: int = 1) -> None:
        _check_quantity(quantity, 1)
        self._catalogue.get(sku)
        self._quantities[sku] = self._quantities.get(sku, 0) + quantity

    def set_quantity(self, sku: str, quantity: int) -> None:
        """Change a line's quantity. Zero removes the line."""
        _check_quantity(quantity, 0)
        if quantity == 0:
            self.remove(sku)
            return
        self._catalogue.get(sku)
        self._quantities[sku] = quantity

    def remove(self, sku: str) -> None:
        if sku not in self._quantities:
            raise UnknownProduct(f"{sku!r} is not in the cart")
        del self._quantities[sku]

    def clear(self) -> None:
        self._quantities.clear()

    @property
    def is_empty(self) -> bool:
        return not self._quantities

    def quantities(self) -> dict[str, int]:
        """A copy of the quantity held for each SKU."""
        return dict(self._quantities)

    def subtotal(self) -> Decimal:
        return sum((line.line_total for line in self), ZERO)

    def total_weight_grams(self) -> int:
        return sum(line.product.weight_grams * line.quantity for line in self)

    def __iter__(self) -> Iterator[CartLine]:
        for sku, quantity in self._quantities.items():
            yield CartLine(self._catalogue.get(sku), quantity)
