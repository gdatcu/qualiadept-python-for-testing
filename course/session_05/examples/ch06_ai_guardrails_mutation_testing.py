"""Session 5 – the examples from Chapter 6 (run and verified).

Run from the project root: python -m examples.ch06_ai_guardrails_mutation_testing
"""
from src.qa_utils.pricing import VAT_RATE, COUPONS, apply_discount, order_total, format_price_ro

# -------------------- Example 1 --------------------
# (continued) – four tests that always pass, whatever the code does
def test_discount_ai_1():
    assert (apply_discount(200.0, 10) == 999, "discount")     # tuple: always true

def test_discount_ai_2():
    result = apply_discount(200.0, 10)                         # the assertion is missing

def test_discount_ai_3():
    assert apply_discount(200.0, 10)                           # any non-zero number passes

def test_discount_ai_4():
    try:
        assert apply_discount(200.0, 10) == 999
    except AssertionError:
        pass                                                   # the failure is "swallowed"


for test in (test_discount_ai_1, test_discount_ai_2, test_discount_ai_3, test_discount_ai_4):
    test()
print("all four “passed”, even though 999 is wrong")   # → all four “passed”, even though 999 is wrong

# -------------------- Example 2 --------------------
# (continued) – uses apply_discount from pricing.py
original = apply_discount

def m_no_rounding(price, percent):
    if price < 0: raise ValueError("negative")
    if not 0 <= percent <= 100: raise ValueError("percent")
    return price * (100 - percent) / 100

def m_limit_100(price, percent):
    if price < 0: raise ValueError("negative")
    if not 0 <= percent < 100: raise ValueError("percent")      # < instead of <=
    return round(price * (100 - percent) / 100, 2)

def m_negative_price_accepted(price, percent):
    if not 0 <= percent <= 100: raise ValueError("percent")
    return round(price * (100 - percent) / 100, 2)

def m_absolute_subtraction(price, percent):
    if price < 0: raise ValueError("negative")
    if not 0 <= percent <= 100: raise ValueError("percent")
    return round(price - percent, 2)

MUTANTS = {"no rounding": m_no_rounding, "100% limit": m_limit_100,
           "negative price accepted": m_negative_price_accepted, "absolute subtraction": m_absolute_subtraction}

def is_killed(mutant, tests):
    """Runs the suite on the mutant: True if at least one test fails."""
    globals()["apply_discount"] = mutant
    try:
        for test in tests:
            try:
                test()
            except BaseException:        # also covers the "DID NOT RAISE" outcome of pytest.raises
                return True
        return False
    finally:
        globals()["apply_discount"] = original

def test_discount_10():
    assert apply_discount(200.0, 10) == 180.0

def test_no_discount():
    assert apply_discount(250.0, 0) == 250.0

weak_suite = [test_discount_10, test_no_discount]
for name, mutant in MUTANTS.items():
    print(f"{name:<24} {'killed' if is_killed(mutant, weak_suite) else 'SURVIVES'}")
# → no rounding              SURVIVES
# → 100% limit               SURVIVES
# → negative price accepted  SURVIVES
# → absolute subtraction     killed

# -------------------- Example 3 --------------------
# (continued) – uses MUTANTS, is_killed and weak_suite from above
import pytest

def test_rounding_to_two_decimals():
    assert apply_discount(19.99, 15) == 16.99

def test_full_discount():
    assert apply_discount(99.99, 100) == 0.0

def test_negative_price():
    with pytest.raises(ValueError):
        apply_discount(-1.0, 10)

strong_suite = weak_suite + [test_rounding_to_two_decimals, test_full_discount, test_negative_price]
killed = sum(is_killed(m, strong_suite) for m in MUTANTS.values())
print(f"Mutants killed: {killed}/{len(MUTANTS)}")   # → Mutants killed: 4/4
