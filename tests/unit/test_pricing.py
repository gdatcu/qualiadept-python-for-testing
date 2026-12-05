"""Unit tests for src/qa_utils/pricing.py (tests/unit/test_pricing.py)."""
import pytest
from qa_utils.pricing import VAT_RATE, apply_discount, order_total


def test_no_discount():
    assert apply_discount(250.0, 0) == 250.0


def test_ten_percent_discount():
    assert apply_discount(200.0, 10) == 180.0


def test_full_discount():
    assert apply_discount(99.99, 100) == 0.0


def test_rounding_to_two_decimals():
    assert apply_discount(19.99, 15) == 16.99


def test_total_with_coupon():
    assert order_total([(100.0, 2)], coupon="qa10") == pytest.approx(217.8)


def test_total_with_standard_vat():
    # fixed in the final framework (Session 5 mission): the expected value follows VAT_RATE (21% since Aug 2025)
    assert order_total([(100.0, 2)]) == pytest.approx(200.0 * (1 + VAT_RATE))
