# Starter code – Challenge 3
import pytest

COUPONS = {"QA10": 10, "QA20": 20}


def apply_coupon(total: float, code: str) -> float:
    key = code.strip().upper()
    if key not in COUPONS:
        raise ValueError(f"Invalid coupon: {code}")
    return round(total * (100 - COUPONS[key]) / 100, 2)


# The AI-generated tests – fix all four, keeping their names
def test_qa10():
    assert (apply_coupon(100.0, "QA10") == 90.0, "QA10 must give 10%")

def test_qa20():
    result = apply_coupon(100.0, "QA20")

def test_invalid_coupon():
    try:
        apply_coupon(100.0, "FAKE")
    except ValueError:
        pass

def test_lowercase():
    assert apply_coupon(100.0, "qa10")

# Verification tests (uncomment them once you complete the code):
# # Verification tests – Challenge 3
# _REAL = apply_coupon
# _BROKEN = {
#     "QA10 without discount": lambda t, c: t if c.strip().upper() == "QA10" else _REAL(t, c),
#     "QA20 gives only 10%": lambda t, c: _REAL(t, "QA10") if c.strip().upper() == "QA20" else _REAL(t, c),
#     "unknown code accepted": lambda t, c: _REAL(t, c) if c.strip().upper() in COUPONS else t,
#     "lowercase ignored": lambda t, c: t if c != c.upper() else _REAL(t, c),
# }
# _tests = [test_qa10, test_qa20, test_invalid_coupon, test_lowercase]
# def _all_pass(impl):
#     globals()["apply_coupon"] = impl
#     try:
#         for t in _tests:
#             try:
#                 t()
#             except BaseException:
#                 return False
#         return True
#     finally:
#         globals()["apply_coupon"] = _REAL
# assert _all_pass(_REAL), "the fixed tests must pass on the correct implementation"
# _survivors = [name for name, impl in _BROKEN.items() if _all_pass(impl)]
# assert not _survivors, f"undetected wrong implementations: {_survivors}"
# print("Challenge 3: all tests passed")   # → Challenge 3: all tests passed
