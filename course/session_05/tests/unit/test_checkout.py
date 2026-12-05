"""The checkout tests, labelled with markers (tests/unit/test_checkout.py)."""
import pytest
from src.qa_utils.pricing import apply_discount, order_total, format_price_ro

PAYMENT_SANDBOX_URL = None      # the address of the payment test environment; not configured here


@pytest.mark.smoke
def test_simple_total():
    assert order_total([(10.0, 1)]) == 12.1


@pytest.mark.smoke
@pytest.mark.regression
def test_coupon_qa20():
    assert order_total([(100.0, 1)], coupon="QA20") == 96.8


@pytest.mark.regression
def test_invalid_coupon():
    with pytest.raises(ValueError, match="Invalid coupon"):
        order_total([(100.0, 1)], coupon="FAKE")


@pytest.mark.regression
@pytest.mark.slow
def test_large_order():
    items = [(0.99, 1)] * 10_000
    assert order_total(items) == pytest.approx(11979.0)


@pytest.mark.xfail(reason="BUG-217: the thousands separator is missing", strict=True)
def test_price_format_with_thousands():
    assert format_price_ro(1234.5) == "1.234,50 lei"


@pytest.mark.skipif(PAYMENT_SANDBOX_URL is None, reason="the payment test environment is not configured")
def test_card_payment():
    assert False, "must not run without PAYMENT_SANDBOX_URL"
