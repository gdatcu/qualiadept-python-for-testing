"""Session 5 – the examples from Chapter 3 (run and verified).

Run from the project root: python -m examples.ch03_assertions_and_reports
"""
from src.qa_utils.pricing import VAT_RATE, COUPONS, apply_discount, order_total, format_price_ro

# -------------------- Example 1 --------------------
# (continued) – uses the functions from pricing.py
try:
    assert apply_discount(100.0, 10) == 91.0
except AssertionError as error:
    print(repr(error))           # → AssertionError()

try:
    assert apply_discount(100.0, 10) == 91.0, "a 10% discount on 100 must be 91"
except AssertionError as error:
    print(error)                 # → a 10% discount on 100 must be 91

# -------------------- Example 2 --------------------
# (continued) – uses the functions from pricing.py
import pytest

with pytest.raises(ValueError, match="negative") as excinfo:
    apply_discount(-5.0, 10)
print(excinfo.type.__name__)   # → ValueError
print(excinfo.value)           # → The price cannot be negative: -5.0

with pytest.raises(ValueError, match=r"between 0 and 100, not 120"):
    apply_discount(100.0, 120)
print("the message contains the wrong value")   # → the message contains the wrong value

# -------------------- Example 3 --------------------
# (continued)
try:
    with pytest.raises(ValueError):
        apply_discount(100.0, 10)          # valid data: nothing is raised
except BaseException as outcome:           # demonstration only: in tests you NEVER catch this outcome
    print(type(outcome).__name__, "-", outcome)   # → Failed - DID NOT RAISE ValueError

# -------------------- Example 4 --------------------
# (continued)
print(0.1 + 0.2 == 0.3)                                       # → False
print(0.1 + 0.2 == pytest.approx(0.3))                        # → True
print(0.3001 == pytest.approx(0.3))                           # → False
print(0.3001 == pytest.approx(0.3, rel=1e-3))                 # → True
print([0.1 + 0.2, 0.2 + 0.4] == pytest.approx([0.3, 0.6]))    # → True
print(order_total([(19.99, 3)]) == pytest.approx(72.56, abs=0.01))   # → True

# -------------------- Example 5 --------------------
# (continued)
assert (apply_discount(100.0, 10) == 91.0, "wrong discount")   # a non-empty tuple: always "true"
print("the assertion “passed” even though the result is wrong")   # → the assertion “passed” even though the result is wrong
