import pytest

from shop.errors import InsufficientStock
from shop.inventory import Inventory


def test_reserve_reduces_available_stock():
    inventory = Inventory({"A": 5})
    inventory.reserve({"A": 3})
    assert inventory.available("A") == 2


def test_reserve_is_all_or_nothing():
    inventory = Inventory({"A": 5, "B": 1})
    with pytest.raises(InsufficientStock):
        inventory.reserve({"A": 2, "B": 2})
    assert inventory.available("A") == 5


def test_release_returns_stock():
    inventory = Inventory({"A": 5})
    inventory.reserve({"A": 5})
    inventory.release({"A": 5})
    assert inventory.available("A") == 5


def test_unknown_sku_has_no_stock():
    assert Inventory({}).available("A") == 0
