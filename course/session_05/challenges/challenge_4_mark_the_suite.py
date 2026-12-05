# Starter code – Challenge 4
import pytest

PYTEST_INI = """
[pytest]
testpaths = tests
"""


def test_admin_login():
    assert "Admin".lower() == "admin"

def test_card_payment():
    assert round(100 * 1.21, 2) == 121.0

def test_order_history():
    assert sorted([3, 1, 2]) == [1, 2, 3]

def test_pdf_invoice_export():
    assert "VAT" in "Invoice no. 17 - total 121.00 lei"

def test_paypal_payment():
    raise RuntimeError("PayPal is not available")

# Verification tests (uncomment them once you complete the code):
# # Verification tests – Challenge 4
# def _names(func):
#     return sorted(m.name for m in getattr(func, "pytestmark", []))
# def _mark(func, name):
#     return [m for m in getattr(func, "pytestmark", []) if m.name == name][0]
# assert _names(test_admin_login) == ["regression", "smoke"]
# assert _names(test_card_payment) == ["regression", "smoke"]
# assert _names(test_order_history) == ["regression"]
# xf = _mark(test_pdf_invoice_export, "xfail")
# assert xf.kwargs.get("strict") is True and "BUG-342" in xf.kwargs.get("reason", "")
# assert _mark(test_paypal_payment, "skip").kwargs.get("reason")
# assert "strict_markers = true" in PYTEST_INI
# assert "smoke:" in PYTEST_INI and "regression:" in PYTEST_INI
# print("Challenge 4: all tests passed")   # → Challenge 4: all tests passed
