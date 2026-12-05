"""Session 1 – the examples from Chapter 2 (run and verified)."""

# -------------------- Example 1 --------------------
expected_status = 200
actual_status = expected_status         # a second name, the SAME object

print(actual_status is expected_status)  # → True
print(type(expected_status).__name__)    # → int

expected_status = 404                    # we move the label to another object
print(actual_status, expected_status)    # → 200 404

# -------------------- Example 2 --------------------
default_roles = ["employee"]
admin_roles = default_roles        # NOT a copy, it is the same object
admin_roles.append("admin")
print(default_roles)               # → ['employee', 'admin']

safe_roles = default_roles.copy()  # a real copy
safe_roles.append("auditor")
print(default_roles)               # → ['employee', 'admin']
print(safe_roles)                  # → ['employee', 'admin', 'auditor']

# -------------------- Example 3 --------------------
expected = [200, 201]
actual = [200, 201]
print(expected == actual)   # → True   (same value)
print(expected is actual)   # → False  (two different lists in memory)

token = None
print(token is None)        # → True   (the recommended form for None)

# -------------------- Example 4 --------------------
try:
    result = "200" + 5
except TypeError as error:
    print(type(error).__name__, "-", error)
# → TypeError - can only concatenate str (not "int") to str

# -------------------- Example 5 --------------------
# 1. Strings (str)
endpoint = "/api/v1/orders"
auth_scheme = "Bearer"

# 2. Integers (int) – no size limit in Python
expected_status = 200
retry_count = 3
big_id = 2**63            # does not "overflow" as in other languages

# 3. Floating-point numbers (float)
response_time_seconds = 0.425
threshold_limit = 1.50

# 4. Booleans (bool)
is_authenticated = True
has_errors = False

# The absence of a value
session_token = None

for value in (endpoint, expected_status, response_time_seconds, is_authenticated, session_token):
    print(type(value).__name__, repr(value))
# → str '/api/v1/orders'
# → int 200
# → float 0.425
# → bool True
# → NoneType None

# -------------------- Example 6 --------------------
for value in [None, False, 0, 0.0, "", [], {}, " ", -1, "False", "0", [0]]:
    print(f"{value!r:>7} -> {bool(value)}")
# →    None -> False
# →   False -> False
# →       0 -> False
# →     0.0 -> False
# →      '' -> False
# →      [] -> False
# →      {} -> False
# →     ' ' -> True
# →      -1 -> True
# → 'False' -> True
# →     '0' -> True
# →     [0] -> True

# -------------------- Example 7 --------------------
raw_price = "149.99"
raw_quantity = "3"

unit_price = float(raw_price)   # 149.99
quantity = int(raw_quantity)    # 3
total = unit_price * quantity

print(total)                    # → 449.97
print(int("  42 \n"))           # → 42      (int() ignores surrounding whitespace)
print(float("1e3"))             # → 1000.0  (scientific notation is accepted)
print(int("1F", 16))            # → 31      (conversion from hexadecimal)

# -------------------- Example 8 --------------------
for raw in ["3.5", "1,450", "", "abc"]:
    try:
        print(int(raw))
    except ValueError as error:
        print("ValueError:", error)
# → ValueError: invalid literal for int() with base 10: '3.5'
# → ValueError: invalid literal for int() with base 10: '1,450'
# → ValueError: invalid literal for int() with base 10: ''
# → ValueError: invalid literal for int() with base 10: 'abc'

# -------------------- Example 9 --------------------
import math
from decimal import Decimal, ROUND_HALF_UP

print(0.1 + 0.2)                          # → 0.30000000000000004
print(0.1 + 0.2 == 0.3)                   # → False
print(math.isclose(0.1 + 0.2, 0.3))       # → True
print(round(0.1 + 0.2, 2) == 0.3)         # → True

# For money: Decimal, built from TEXT, not from a float
print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))  # → True

# "Banker's rounding": round() rounds to the nearest EVEN number
print(round(0.5), round(1.5), round(2.5))  # → 0 2 2
print(round(2.675, 2))                     # → 2.67  (2.675 is stored as 2.67499999...)
print(Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))  # → 2.68

# -------------------- Example 10 --------------------
query_params = {"is_discount_applied": "false"}   # this is how the URL parameter arrives

is_discount = bool(query_params.get("is_discount_applied"))
print(is_discount)   # → True  ← every customer gets the discount!

# The correct version: compare the text explicitly
is_discount = str(query_params.get("is_discount_applied", "")).strip().lower() in ("true", "1", "yes")
print(is_discount)   # → False
