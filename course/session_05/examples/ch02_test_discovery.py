"""Session 5 – the examples from Chapter 2 (run and verified).

Run from the project root: python -m examples.ch02_test_discovery
"""
from src.qa_utils.pricing import VAT_RATE, COUPONS, apply_discount, order_total, format_price_ro

# -------------------- Example 1 --------------------
def is_test_file(filename: str) -> bool:
    return filename.endswith(".py") and (filename.startswith("test_") or filename.endswith("_test.py"))

def is_test_function(name: str) -> bool:
    return name.startswith("test")

def is_test_class(name: str, has_init: bool) -> bool:
    return name.startswith("Test") and not has_init


for f in ["test_pricing.py", "pricing_test.py", "tests_pricing.py", "testpricing.py", "pricing.py"]:
    print(f"{f:<18} {'collected' if is_test_file(f) else 'ignored'}")
# → test_pricing.py    collected
# → pricing_test.py    collected
# → tests_pricing.py   ignored
# → testpricing.py     ignored
# → pricing.py         ignored
print([n for n in ["test_total", "testTotal", "check_total", "Test_total"] if is_test_function(n)])   # → ['test_total', 'testTotal']
print(is_test_class("TestCheckout", has_init=False), is_test_class("TestCheckout", has_init=True))   # → True False
