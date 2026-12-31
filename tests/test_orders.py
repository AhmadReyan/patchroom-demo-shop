from decimal import Decimal

import pytest

from shop.errors import InsufficientStock, InvalidOrderState, UnknownOrder
from shop.orders import OrderService, OrderStatus


@pytest.fixture
def service(inventory):
    return OrderService(inventory)


def test_placing_an_order_reserves_stock_and_keeps_the_quote(service, inventory, cart, today):
    cart.add("KB-001", 2)
    order = service.place(cart, region="OR", code="SAVE20", today=today)
    assert order.status is OrderStatus.PLACED
    assert order.quote.total == Decimal("96.00")
    assert inventory.available("KB-001") == 8
    assert cart.is_empty


def test_order_ids_are_unique(service, cart, today):
    cart.add("CB-001")
    first = service.place(cart, region="TX", today=today)
    cart.add("CB-001")
    second = service.place(cart, region="TX", today=today)
    assert first.order_id != second.order_id


def test_out_of_stock_leaves_cart_untouched(service, cart, today):
    cart.add("KB-001", 11)
    with pytest.raises(InsufficientStock):
        service.place(cart, region="TX", today=today)
    assert not cart.is_empty


def test_pay_then_ship(service, cart, today):
    cart.add("MS-001")
    order = service.place(cart, region="TX", today=today)
    service.pay(order.order_id)
    service.ship(order.order_id)
    assert service.get(order.order_id).status is OrderStatus.SHIPPED


def test_cannot_ship_unpaid_order(service, cart, today):
    cart.add("MS-001")
    order = service.place(cart, region="TX", today=today)
    with pytest.raises(InvalidOrderState):
        service.ship(order.order_id)


def test_cancel_releases_stock(service, inventory, cart, today):
    cart.add("MS-001", 4)
    order = service.place(cart, region="TX", today=today)
    service.cancel(order.order_id)
    assert inventory.available("MS-001") == 10
    with pytest.raises(InvalidOrderState):
        service.cancel(order.order_id)


def test_unknown_order(service):
    with pytest.raises(UnknownOrder):
        service.get("ORD-9999")
