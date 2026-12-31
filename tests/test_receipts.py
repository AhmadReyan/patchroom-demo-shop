from shop.pricing import price_cart
from shop.receipts import render_receipt


def test_receipt_lists_lines_and_totals(cart, today):
    cart.add("MS-001", 2)
    quote = price_cart(cart, region="TX", today=today)
    text = render_receipt(list(cart), quote)
    assert "2 x Wireless Mouse" in text
    assert "$50.00" in text
    assert text.splitlines()[-1].startswith("Total")
    assert text.splitlines()[-1].endswith("$59.12")


def test_receipt_shows_discount_only_when_there_is_one(cart, today):
    cart.add("KB-001")
    plain = render_receipt(list(cart), price_cart(cart, region="OR", today=today))
    reduced = render_receipt(
        list(cart), price_cart(cart, region="OR", code="SAVE20", today=today)
    )
    assert "Discount" not in plain
    assert "-$12.00" in reduced
