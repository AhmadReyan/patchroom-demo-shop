from datetime import date

import pytest

from shop.cart import Cart
from shop.catalogue import default_catalogue
from shop.inventory import Inventory


@pytest.fixture
def catalogue():
    return default_catalogue()


@pytest.fixture
def cart(catalogue):
    return Cart(catalogue)


@pytest.fixture
def inventory(catalogue):
    return Inventory({product.sku: 10 for product in catalogue})


@pytest.fixture
def today():
    return date(2026, 6, 1)
