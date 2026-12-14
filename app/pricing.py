from __future__ import annotations
from decimal import Decimal, ROUND_HALF_UP

GST_RATE = Decimal("0.18")
SHIPPING_FEE = Decimal("99")
FREE_SHIPPING_FROM = Decimal("1000")


def money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def subtotal(items: list[dict]) -> Decimal:
    return sum((Decimal(str(i["price"])) * i["qty"] for i in items), Decimal("0"))


def apply_coupon(amount: Decimal, code: str | None) -> Decimal:
    """Return the discount for this coupon. See REQUIREMENT.md rules 4-8."""
    return Decimal("0")


def order_total(items: list[dict], coupon: str | None = None) -> Decimal:
    sub = subtotal(items)
    discounted = sub - apply_coupon(sub, coupon)
    shipping = Decimal("0") if discounted > FREE_SHIPPING_FROM else SHIPPING_FEE
    return money(discounted + discounted * GST_RATE + shipping)
