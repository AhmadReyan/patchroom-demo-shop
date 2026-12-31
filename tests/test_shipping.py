from decimal import Decimal

import pytest

from shop.errors import UnknownShippingMethod
from shop.shipping import shipping_cost


def test_standard_shipping_below_free_threshold():
    assert shipping_cost("standard", Decimal("74.99"), 500) == Decimal("5.99")


def test_standard_shipping_is_free_at_threshold():
    assert shipping_cost("standard", Decimal("75.00"), 500) == Decimal("0.00")


def test_express_is_never_free():
    assert shipping_cost("express", Decimal("500.00"), 500) == Decimal("14.99")


def test_heavy_parcel_surcharge_per_started_kilogram():
    assert shipping_cost("express", Decimal("10.00"), 5001) == Decimal("16.49")
    assert shipping_cost("express", Decimal("10.00"), 7000) == Decimal("17.99")


def test_pickup_costs_nothing():
    assert shipping_cost("pickup", Decimal("1.00"), 20000) == Decimal("0.00")


def test_unknown_method():
    with pytest.raises(UnknownShippingMethod):
        shipping_cost("drone", Decimal("1.00"), 1)
