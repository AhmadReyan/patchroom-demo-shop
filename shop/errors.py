"""Errors the shop raises. All of them derive from ShopError."""


class ShopError(Exception):
    """Base class for every error raised by the shop."""


class UnknownProduct(ShopError):
    """No product, or no cart line, has the requested SKU."""


class InvalidQuantity(ShopError):
    """A quantity is not a positive whole number."""


class InsufficientStock(ShopError):
    """There is not enough stock to reserve."""


class InvalidDiscount(ShopError):
    """A discount code is unknown, expired or not yet applicable."""


class UnknownRegion(ShopError):
    """The shop has no tax rate for the region."""


class UnknownShippingMethod(ShopError):
    """The shop does not offer the shipping method."""


class EmptyCart(ShopError):
    """An empty cart cannot be priced or ordered."""


class UnknownOrder(ShopError):
    """No order has the requested id."""


class InvalidOrderState(ShopError):
    """The order's status does not allow the operation."""
