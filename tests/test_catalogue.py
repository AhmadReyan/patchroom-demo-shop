from decimal import Decimal

import pytest

from shop.catalogue import Catalogue, Product
from shop.errors import UnknownProduct


def test_get_returns_product(catalogue):
    assert catalogue.get("KB-001").price == Decimal("60.00")


def test_get_unknown_sku(catalogue):
    with pytest.raises(UnknownProduct):
        catalogue.get("NOPE")


def test_in_category_is_sorted_by_name(catalogue):
    names = [product.name for product in catalogue.in_category("accessories")]
    assert names == sorted(names)
    assert names


def test_search_ignores_case(catalogue):
    assert [p.sku for p in catalogue.search("KEYBOARD")] == ["KB-001"]


def test_duplicate_sku_is_refused():
    product = Product("A", "Thing", Decimal("1.00"), "misc", 10)
    catalogue = Catalogue([product])
    with pytest.raises(ValueError):
        catalogue.add(product)


def test_negative_price_is_refused():
    with pytest.raises(ValueError):
        Product("A", "Thing", Decimal("-1.00"), "misc", 10)
