from decimal import Decimal

import pytest

from shop.errors import InvalidQuantity, UnknownProduct


def test_new_cart_is_empty(cart):
    assert cart.is_empty
    assert cart.subtotal() == Decimal("0.00")


def test_adding_the_same_sku_merges_lines(cart):
    cart.add("MS-001")
    cart.add("MS-001", 2)
    assert [(line.product.sku, line.quantity) for line in cart] == [("MS-001", 3)]


def test_subtotal_and_weight(cart):
    cart.add("KB-001", 2)
    cart.add("CB-001")
    assert cart.subtotal() == Decimal("129.50")
    assert cart.total_weight_grams() == 1860


def test_set_quantity_to_zero_removes_line(cart):
    cart.add("KB-001")
    cart.set_quantity("KB-001", 0)
    assert cart.is_empty


@pytest.mark.parametrize("quantity", [0, -1, 1.5])
def test_add_refuses_bad_quantity(cart, quantity):
    with pytest.raises(InvalidQuantity):
        cart.add("KB-001", quantity)


def test_add_refuses_unknown_sku(cart):
    with pytest.raises(UnknownProduct):
        cart.add("NOPE")


def test_remove_missing_line(cart):
    with pytest.raises(UnknownProduct):
        cart.remove("KB-001")
