from decimal import Decimal

from app.pricing import order_total


def test_small_order_pays_shipping():
    assert order_total([{"price": 100, "qty": 2}]) == Decimal("335.00")


def test_free_shipping_at_exactly_1000():
    assert order_total([{"price": 500, "qty": 2}]) == Decimal("1180.00")
