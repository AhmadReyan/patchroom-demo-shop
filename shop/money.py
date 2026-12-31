"""Money helpers. Amounts are Decimal values with two decimal places."""

from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")
ZERO = Decimal("0.00")


def to_money(value: Decimal | int | str) -> Decimal:
    """Convert a value to an amount of money, rounding half up to cents.

    Floats are refused because they cannot hold most amounts exactly.
    """
    if isinstance(value, float):
        raise TypeError("money cannot be built from a float")
    return Decimal(value).quantize(CENT, rounding=ROUND_HALF_UP)


def format_money(amount: Decimal) -> str:
    """Format an amount for people, for example $1,234.50."""
    sign = "-" if amount < 0 else ""
    return f"{sign}${abs(to_money(amount)):,.2f}"
