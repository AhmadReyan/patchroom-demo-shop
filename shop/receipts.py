"""Plain-text receipts."""

from collections.abc import Iterable
from decimal import Decimal

from shop.cart import CartLine
from shop.money import format_money
from shop.pricing import Quote

WIDTH = 44


def _row(label: str, amount: Decimal) -> str:
    value = format_money(amount)
    return f"{label:<{WIDTH - len(value)}}{value}"


def render_receipt(lines: Iterable[CartLine], quote: Quote) -> str:
    """A receipt with one row per cart line, then the totals."""
    rows = [
        _row(f"{line.quantity} x {line.product.name}", line.line_total) for line in lines
    ]
    rows.append("-" * WIDTH)
    rows.append(_row("Subtotal", quote.subtotal))
    if quote.discount:
        rows.append(_row("Discount", -quote.discount))
    rows.append(_row("Tax", quote.tax))
    rows.append(_row("Shipping", quote.shipping))
    rows.append(_row("Total", quote.total))
    return "\n".join(rows)
