"""Session 1 – the examples from Chapter 6 (run and verified)."""

# -------------------- Example 1 --------------------
# Typical carelessly generated code:
# response = client.post("/api/login", json=payload)
# assert response.status_code is not None   # ALWAYS passes, even if the server crashed
# assert "token" in response.text           # also passes for the text "token invalid"!

# A demonstration, without a server: a discount function and two tests
def apply_discount(price, percent):
    return round(price * (1 - percent / 100), 2)

def broken_apply_discount(price, percent):        # the "mutant": the sign was flipped
    return round(price * (1 + percent / 100), 2)

def weak_test(fn):
    result = fn(100, 20)
    assert result is not None and isinstance(result, float)

def strict_test(fn):
    assert fn(100, 20) == 80.0
    assert fn(149.99, 0) == 149.99

for fn in (apply_discount, broken_apply_discount):
    for test in (weak_test, strict_test):
        try:
            test(fn)
            verdict = "PASS"
        except AssertionError:
            verdict = "FAIL"
        print(f"{fn.__name__:<22} {test.__name__:<12} {verdict}")
# → apply_discount         weak_test    PASS
# → apply_discount         strict_test  PASS
# → broken_apply_discount  weak_test    PASS
# → broken_apply_discount  strict_test  FAIL
