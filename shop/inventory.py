"""Stock levels."""

from collections.abc import Mapping

from shop.errors import InsufficientStock


class Inventory:
    """Units available for each SKU."""

    def __init__(self, stock: Mapping[str, int]) -> None:
        self._stock = dict(stock)

    def available(self, sku: str) -> int:
        return self._stock.get(sku, 0)

    def reserve(self, quantities: Mapping[str, int]) -> None:
        """Take units out of stock, either all of them or none."""
        short = [sku for sku, wanted in quantities.items() if wanted > self.available(sku)]
        if short:
            raise InsufficientStock(f"not enough stock for {', '.join(sorted(short))}")
        for sku, wanted in quantities.items():
            self._stock[sku] -= wanted

    def release(self, quantities: Mapping[str, int]) -> None:
        """Put reserved units back."""
        for sku, count in quantities.items():
            self._stock[sku] = self.available(sku) + count
