import pytest


def apply_discount(price: float, percent: float) -> float:
    """The price after a percentage discount, rounded to 2 decimals."""
    if price < 0:
        raise ValueError(f"The price cannot be negative: {price}")
    if not 0 <= percent <= 100:
        raise ValueError(f"The percentage must be between 0 and 100, not {percent}")
    return round(price * (100 - percent) / 100, 2)


# Write your tests here: test_..., test_..., (at least 6)
def test_example():
    pass


def test_no_discount():
    assert apply_discount(250.0, 0) == 250.0

def test_ten_percent_discount():
    assert apply_discount(200.0, 10) == 180.0

def test_rounding_to_two_decimals():
    assert apply_discount(19.99, 15) == 16.99

def test_full_discount():
    assert apply_discount(99.99, 100) == 0.0

def test_percentage_over_100():
    with pytest.raises(ValueError, match="between 0 and 100"):
        apply_discount(100.0, 100.5)

def test_negative_percentage():
    with pytest.raises(ValueError):
        apply_discount(100.0, -1)

def test_negative_price():
    with pytest.raises(ValueError, match="negative"):
        apply_discount(-0.01, 10)


# Verification tests – Challenge 1
_REAL = apply_discount

def _m_no_rounding(price, percent):
    if price < 0 or not 0 <= percent <= 100:
        return _REAL(price, percent)
    return price * (100 - percent) / 100

def _m_100_rejected(price, percent):
    if percent == 100:
        raise ValueError("percent")
    return _REAL(price, percent)

def _m_over_100_accepted(price, percent):
    if 100 < percent <= 200:
        return 0.0
    return _REAL(price, percent)

def _m_negative_price_accepted(price, percent):
    if price < 0 and 0 <= percent <= 100:
        return round(price * (100 - percent) / 100, 2)
    return _REAL(price, percent)

def _m_absolute_subtraction(price, percent):
    if price < 0 or not 0 <= percent <= 100:
        return _REAL(price, percent)
    return round(price - percent, 2)

_MUTANTS = {"no rounding": _m_no_rounding, "100% rejected": _m_100_rejected,
            "percentage over 100 accepted": _m_over_100_accepted,
            "negative price accepted": _m_negative_price_accepted, "absolute subtraction": _m_absolute_subtraction}
_tests = [f for n, f in list(globals().items()) if n.startswith("test_") and callable(f)]
assert len(_tests) >= 6, f"you only have {len(_tests)} tests; write at least 6"
def _suite_passes(impl):
    globals()["apply_discount"] = impl
    try:
        for t in _tests:
            try:
                t()
            except BaseException:
                return False
        return True
    finally:
        globals()["apply_discount"] = _REAL
assert _suite_passes(_REAL), "the tests must pass on the correct implementation"
_survivors = [name for name, m in _MUTANTS.items() if _suite_passes(m)]
assert not _survivors, f"surviving mutants: {_survivors}"
print("Challenge 1: all tests passed")   # → Challenge 1: all tests passed
