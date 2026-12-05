"""Session 5 – the examples from Chapter 1 (run and verified).

Run from the project root: python -m examples.ch01_why_pytest
"""
from src.qa_utils.pricing import VAT_RATE, COUPONS, apply_discount, order_total, format_price_ro

# -------------------- Example 1 --------------------
# (continued) – uses the functions from pricing.py above
print(apply_discount(200.0, 10))                         # → 180.0
print(order_total([(100.0, 2)], coupon="qa10"))          # → 217.8
print(order_total([(19.99, 3)]))                         # → 72.56
print(format_price_ro(1234.5))                           # → 1234,50 lei

# -------------------- Example 2 --------------------
# (continued) – uses the functions from pricing.py
import io
import unittest


class TestApplyDiscount(unittest.TestCase):
    def test_ten_percent_discount(self):
        self.assertEqual(apply_discount(200.0, 10), 180.0)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            apply_discount(-1.0, 10)

    def test_total_with_coupon(self):
        self.assertAlmostEqual(order_total([(100.0, 2)], coupon="qa10"), 217.8, places=2)


suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestApplyDiscount)
result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
print(result.testsRun, "tests run, success:", result.wasSuccessful())   # → 3 tests run, success: True

# -------------------- Example 3 --------------------
# (continued) – uses the functions from pricing.py
import pytest


def test_ten_percent_discount():
    assert apply_discount(200.0, 10) == 180.0


def test_negative_price():
    with pytest.raises(ValueError):
        apply_discount(-1.0, 10)


def test_total_with_coupon():
    assert order_total([(100.0, 2)], coupon="qa10") == pytest.approx(217.8)
