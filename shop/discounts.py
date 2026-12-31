"""Discount codes."""

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from shop.errors import InvalidDiscount
from shop.money import ZERO, format_money, to_money


@dataclass(frozen=True, kw_only=True)
class _Discount:
    """Rules every kind of discount code shares."""

    minimum_spend: Decimal = ZERO
    expires_on: date | None = None

    def _check(self, code: str, subtotal: Decimal, today: date) -> None:
        if self.expires_on is not None and today > self.expires_on:
            raise InvalidDiscount(f"{code} has expired")
        if subtotal < self.minimum_spend:
            minimum = format_money(self.minimum_spend)
            raise InvalidDiscount(f"{code} needs a subtotal of at least {minimum}")


@dataclass(frozen=True)
class PercentageDiscount(_Discount):
    code: str
    percent: int

    def __post_init__(self) -> None:
        if not 0 < self.percent <= 100:
            raise ValueError("percent must be between 1 and 100")

    def amount_for(self, subtotal: Decimal, today: date) -> Decimal:
        """The amount taken off the subtotal."""
        self._check(self.code, subtotal, today)
        return to_money(subtotal * self.percent / 100)


@dataclass(frozen=True)
class FixedDiscount(_Discount):
    code: str
    amount: Decimal

    def __post_init__(self) -> None:
        if self.amount <= 0:
            raise ValueError("amount must be positive")

    def amount_for(self, subtotal: Decimal, today: date) -> Decimal:
        """The amount taken off, never more than the subtotal."""
        self._check(self.code, subtotal, today)
        return min(self.amount, subtotal)


Discount = PercentageDiscount | FixedDiscount


class DiscountRegistry:
    """Discount codes, looked up without regard to case."""

    def __init__(self, discounts: Iterable[Discount] = ()) -> None:
        self._discounts = {d.code.upper(): d for d in discounts}

    def get(self, code: str) -> Discount:
        try:
            return self._discounts[code.strip().upper()]
        except KeyError:
            raise InvalidDiscount(f"unknown discount code {code!r}") from None


def default_discounts() -> DiscountRegistry:
    """The codes currently being offered."""
    return DiscountRegistry(
        [
            PercentageDiscount("SAVE20", percent=20),
            PercentageDiscount("WELCOME5", percent=5),
            FixedDiscount("TAKE10", amount=Decimal("10.00"), minimum_spend=Decimal("50.00")),
        ]
    )
