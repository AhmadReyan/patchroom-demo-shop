from decimal import Decimal

import pytest

from shop.errors import EmptyCart, InvalidDiscount
from shop.pricing import price_cart


def test_plain_quote_with_tax_and_shipping(cart, today):
    cart.add("MS-001")
    quote = price_cart(cart, region="TX", today=today)
    assert quote.subtotal == Decimal("25.00")
    assert quote.discount == Decimal("0.00")
    assert quote.tax == Decimal("1.56")
    assert quote.shipping == Decimal("5.99")
    assert quote.total == Decimal("32.55")


def test_percentage_code_in_a_tax_free_region(cart, today):
    cart.add("KB-001", 2)
    quote = price_cart(cart, region="OR", code="SAVE20", today=today)
    assert quote.discount == Decimal("24.00")
    assert quote.total == Decimal("96.00")


def test_free_shipping_uses_the_discounted_subtotal(cart, today):
    cart.add("KB-001")
    cart.add("MS-001")
    quote = price_cart(cart, region="OR", code="SAVE20", today=today)
    assert quote.shipping == Decimal("5.99")
    assert quote.total == Decimal("73.99")


def test_discount_minimum_spend_is_enforced(cart, today):
    cart.add("CB-001")
    with pytest.raises(InvalidDiscount):
        price_cart(cart, region="OR", code="TAKE10", today=today)


def test_empty_cart_cannot_be_priced(cart, today):
    with pytest.raises(EmptyCart):
        price_cart(cart, region="TX", today=today)
