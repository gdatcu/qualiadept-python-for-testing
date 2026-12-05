"""Price calculation with discounts – the component tested in Session 5 (src/qa_utils/pricing.py)."""

VAT_RATE = 0.21                       # Romania's standard VAT rate, since 1 August 2025
COUPONS = {"QA10": 10, "QA20": 20}    # code -> discount percentage


def apply_discount(price: float, percent: float) -> float:
    """The price after a percentage discount, rounded to 2 decimals."""
    if price < 0:
        raise ValueError(f"The price cannot be negative: {price}")
    if not 0 <= percent <= 100:
        raise ValueError(f"The percentage must be between 0 and 100, not {percent}")
    return round(price * (100 - percent) / 100, 2)


def order_total(items: list, coupon: str | None = None, vat_rate: float = VAT_RATE) -> float:
    """The order total: subtotal, minus the coupon, plus VAT, rounded to 2 decimals."""
    subtotal = 0.0
    for price, quantity in items:
        if not isinstance(quantity, int) or quantity < 1:
            raise ValueError(f"Invalid quantity: {quantity!r}")
        subtotal += price * quantity
    if coupon is not None:
        code = coupon.strip().upper()
        if code not in COUPONS:
            raise ValueError(f"Invalid coupon: {coupon}")
        subtotal = subtotal * (100 - COUPONS[code]) / 100
    return round(subtotal * (1 + vat_rate), 2)


def format_price_ro(value: float) -> str:
    """The price in Romanian format, for example 1.234,50 lei (has a known bug: BUG-217)."""
    return f"{value:.2f}".replace(".", ",") + " lei"
