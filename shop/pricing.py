"""Turn a cart into a priced quote."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from shop.cart import Cart
from shop.discounts import DiscountRegistry, default_discounts
from shop.errors import EmptyCart
from shop.money import ZERO
from shop.shipping import shipping_cost
from shop.tax import tax_for


@dataclass(frozen=True)
class Quote:
    subtotal: Decimal
    discount: Decimal
    tax: Decimal
    shipping: Decimal
    total: Decimal


def price_cart(
    cart: Cart,
    *,
    region: str,
    code: str | None = None,
    method: str = "standard",
    today: date | None = None,
    discounts: DiscountRegistry | None = None,
) -> Quote:
    """Price a cart for a region, discount code and shipping method."""
    if cart.is_empty:
        raise EmptyCart("there is nothing to price")
    subtotal = cart.subtotal()
    discount = ZERO
    if code:
        registry = discounts or default_discounts()
        discount = registry.get(code).amount_for(subtotal, today or date.today())
    merchandise = subtotal - discount
    tax = tax_for(subtotal, region)
    shipping = shipping_cost(method, merchandise, cart.total_weight_grams())
    return Quote(
        subtotal=subtotal,
        discount=discount,
        tax=tax,
        shipping=shipping,
        total=merchandise + tax + shipping,
    )
