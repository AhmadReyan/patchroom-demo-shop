from decimal import Decimal

import pytest

from shop.errors import UnknownRegion
from shop.tax import tax_for


@pytest.mark.parametrize(
    "region, expected",
    [("CA", "7.25"), ("NY", "8.88"), ("TX", "6.25"), ("OR", "0.00")],
)
def test_tax_on_one_hundred(region, expected):
    assert tax_for(Decimal("100.00"), region) == Decimal(expected)


def test_region_is_case_insensitive():
    assert tax_for(Decimal("10.00"), "tx") == Decimal("0.63")


def test_unknown_region():
    with pytest.raises(UnknownRegion):
        tax_for(Decimal("10.00"), "ZZ")
