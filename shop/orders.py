"""Placing orders and moving them through their lifecycle."""

from dataclasses import dataclass
from datetime import date
from enum import Enum
from itertools import count

from shop.cart import Cart
from shop.errors import InvalidOrderState, UnknownOrder
from shop.inventory import Inventory
from shop.pricing import Quote, price_cart


class OrderStatus(Enum):
    PLACED = "placed"
    PAID = "paid"
    SHIPPED = "shipped"
    CANCELLED = "cancelled"


@dataclass
class Order:
    order_id: str
    quantities: dict[str, int]
    quote: Quote
    status: OrderStatus = OrderStatus.PLACED


class OrderService:
    """Keeps orders in memory and reserves stock for them."""

    def __init__(self, inventory: Inventory) -> None:
        self._inventory = inventory
        self._orders: dict[str, Order] = {}
        self._numbers = count(1)

    def place(
        self,
        cart: Cart,
        *,
        region: str,
        code: str | None = None,
        method: str = "standard",
        today: date | None = None,
    ) -> Order:
        """Price the cart, reserve its stock and empty it."""
        quote = price_cart(cart, region=region, code=code, method=method, today=today)
        quantities = cart.quantities()
        self._inventory.reserve(quantities)
        order = Order(f"ORD-{next(self._numbers):04d}", quantities, quote)
        self._orders[order.order_id] = order
        cart.clear()
        return order

    def get(self, order_id: str) -> Order:
        try:
            return self._orders[order_id]
        except KeyError:
            raise UnknownOrder(f"no order {order_id!r}") from None

    def pay(self, order_id: str) -> None:
        self._move(order_id, {OrderStatus.PLACED}, OrderStatus.PAID)

    def ship(self, order_id: str) -> None:
        self._move(order_id, {OrderStatus.PAID}, OrderStatus.SHIPPED)

    def cancel(self, order_id: str) -> None:
        """Cancel an order that has not shipped and return its stock."""
        order = self._move(
            order_id, {OrderStatus.PLACED, OrderStatus.PAID}, OrderStatus.CANCELLED
        )
        self._inventory.release(order.quantities)

    def _move(self, order_id: str, allowed: set[OrderStatus], new: OrderStatus) -> Order:
        order = self.get(order_id)
        if order.status not in allowed:
            raise InvalidOrderState(
                f"{order_id} is {order.status.value}, so it cannot become {new.value}"
            )
        order.status = new
        return order
