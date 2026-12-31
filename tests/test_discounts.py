from datetime import date
from decimal import Decimal

import pytest

from shop.discounts import FixedDiscount, PercentageDiscount, default_discounts
from shop.errors import InvalidDiscount


def test_percentage_discount(today):
    discount = PercentageDiscount("TEN", percent=10)
    assert discount.amount_for(Decimal("59.99"), today) == Decimal("6.00")


def test_fixed_discount_never_exceeds_subtotal(today):
    discount = FixedDiscount("BIG", amount=Decimal("50.00"))
    assert discount.amount_for(Decimal("20.00"), today) == Decimal("20.00")


def test_minimum_spend(today):
    discount = FixedDiscount("MIN", amount=Decimal("5.00"), minimum_spend=Decimal("30.00"))
    with pytest.raises(InvalidDiscount):
        discount.amount_for(Decimal("29.99"), today)
    assert discount.amount_for(Decimal("30.00"), today) == Decimal("5.00")


def test_expiry_date_is_inclusive():
    discount = PercentageDiscount("OLD", percent=10, expires_on=date(2026, 6, 1))
    assert discount.amount_for(Decimal("10.00"), date(2026, 6, 1)) == Decimal("1.00")
    with pytest.raises(InvalidDiscount):
        discount.amount_for(Decimal("10.00"), date(2026, 6, 2))


@pytest.mark.parametrize("percent", [0, 101])
def test_percentage_out_of_range(percent):
    with pytest.raises(ValueError):
        PercentageDiscount("BAD", percent=percent)


def test_lookup_ignores_case_and_spaces():
    assert default_discounts().get(" save20 ").code == "SAVE20"


def test_lookup_unknown_code():
    with pytest.raises(InvalidDiscount):
        default_discounts().get("NOPE")
