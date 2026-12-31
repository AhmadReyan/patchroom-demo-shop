from decimal import Decimal

import pytest

from shop.money import format_money, to_money


@pytest.mark.parametrize(
    "value, expected",
    [("1", "1.00"), ("2.005", "2.01"), ("2.004", "2.00"), (7, "7.00")],
)
def test_to_money_rounds_half_up_to_cents(value, expected):
    assert to_money(value) == Decimal(expected)


def test_to_money_refuses_floats():
    with pytest.raises(TypeError):
        to_money(1.1)


def test_format_money():
    assert format_money(Decimal("1234.5")) == "$1,234.50"
    assert format_money(Decimal("-3")) == "-$3.00"
