"""Session 5 – the examples from Chapter 5 (run and verified).

Run from the project root: python -m examples.ch05_markers
"""
from src.qa_utils.pricing import VAT_RATE, COUPONS, apply_discount, order_total, format_price_ro

# -------------------- Example 1 --------------------
def format_price_ro(value: float) -> str:
    """The price in Romanian format, for example 1.234,50 lei (BUG-217 fixed)."""
    return f"{value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " lei"

print(format_price_ro(1234.5))       # → 1.234,50 lei
print(format_price_ro(1234567.891))  # → 1.234.567,89 lei
print(format_price_ro(5))            # → 5,00 lei
