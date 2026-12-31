"""Shipping methods and their cost."""

from dataclasses import dataclass
from decimal import Decimal

from shop.errors import UnknownShippingMethod
from shop.money import ZERO


@dataclass(frozen=True)
class ShippingMethod:
    name: str
    base_cost: Decimal
    free_from: Decimal | None = None
    charges_for_weight: bool = True


METHODS = {
    method.name: method
    for method in (
        ShippingMethod("standard", Decimal("5.99"), free_from=Decimal("75.00")),
        ShippingMethod("express", Decimal("14.99")),
        ShippingMethod("pickup", ZERO, charges_for_weight=False),
    )
}

INCLUDED_GRAMS = 5000
COST_PER_EXTRA_KG = Decimal("1.50")


def _weight_surcharge(weight_grams: int) -> Decimal:
    """A charge for each started kilogram above the included weight."""
    extra = max(0, weight_grams - INCLUDED_GRAMS)
    started_kilograms = (extra + 999) // 1000
    return COST_PER_EXTRA_KG * started_kilograms


def shipping_cost(method_name: str, merchandise_total: Decimal, weight_grams: int) -> Decimal:
    """The cost of sending a parcel.

    A method with a free threshold costs nothing, surcharge included, once the
    merchandise total reaches it.
    """
    try:
        method = METHODS[method_name]
    except KeyError:
        raise UnknownShippingMethod(f"unknown shipping method {method_name!r}") from None
    if method.free_from is not None and merchandise_total >= method.free_from:
        return ZERO
    if not method.charges_for_weight:
        return method.base_cost
    return method.base_cost + _weight_surcharge(weight_grams)
