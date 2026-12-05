"""Session 2 – the examples from Chapter 3 (run and verified)."""

# -------------------- Example 1 --------------------
def classify_status(code: int) -> str:
    if 200 <= code < 300:           # comparisons can be chained, as in maths
        return "success"
    elif code in (301, 302, 307, 308):
        return "redirect"
    elif 400 <= code < 500:
        return "client error"
    elif code >= 500:
        return "server error"
    else:
        return "unknown"

for code in (200, 201, 302, 404, 422, 503, 99):
    print(code, "->", classify_status(code))
# → 200 -> success
# → 201 -> success
# → 302 -> redirect
# → 404 -> client error
# → 422 -> client error
# → 503 -> server error
# → 99 -> unknown

# -------------------- Example 2 --------------------
recorded_errors = []

# Instead of: if len(recorded_errors) == 0:
if not recorded_errors:
    print("Test passed: no errors were recorded!")   # → Test passed: no errors were recorded!
else:
    print(f"Test failed with errors: {recorded_errors}")

# Careful: {} creates an empty dictionary, not an empty set!
print(type({}).__name__, type(set()).__name__)       # → dict set

# -------------------- Example 3 --------------------
status_code = 200
response_time_sec = 0.45

if status_code == 200 and response_time_sec < 1.0:
    print("The functional and performance SLA is met!")
# → The functional and performance SLA is met!

error_banner = "Account locked: you exceeded the maximum number of attempts (Code: AUTH_09)"
if "locked" in error_banner and "AUTH_09" in error_banner:
    print("The correct security banner is displayed.")
# → The correct security banner is displayed.

allowed_roles = ["admin", "super_admin", "auditor"]
current_role = "tester"
if current_role not in allowed_roles:
    print(f"Access restricted for role: {current_role}")
# → Access restricted for role: tester

# -------------------- Example 4 --------------------
user = {"email": "ana@qa.ro", "role": "admin"}
print("email" in user)            # → True
print("ana@qa.ro" in user)        # → False
print("ana@qa.ro" in user.values())   # → True
print("adm" in "admin", "adm" in ["admin"])   # → True False

# -------------------- Example 5 --------------------
print(0 or "default")               # → default
print("" or None or "last")         # → last
print("admin" and "access granted") # → access granted
print([] and "never reached")       # → []

# Classic guard: first check we have a dictionary, then that it has the key
response = None
print(response is not None and response.get("token") == "abc")   # → False

# -------------------- Example 6 --------------------
products = [
    {"name": "Laptop Pro", "price": 1200, "in_stock": True},
    {"name": "Mouse", "price": 25, "in_stock": False},
    {"name": "4K Monitor", "price": 450, "in_stock": True},
]
print(all(p["price"] > 0 for p in products))    # → True
print(any(not p["in_stock"] for p in products)) # → True
print(all(p["in_stock"] for p in products))     # → False

# The trap: all() on an empty list is True (there is no counter-example)
print(all(p["price"] > 0 for p in []))          # → True

# -------------------- Example 7 --------------------
time_ms = 850
label = "SLOW" if time_ms > 500 else "OK"
print(label)             # → SLOW

# -------------------- Example 8 --------------------
def interpret(response: dict) -> str:
    match response:
        case {"status": 200, "data": {"token": str(token)}}:
            return f"authenticated, {len(token)}-character token"
        case {"status": 401 | 403}:
            return "access denied"
        case {"status": int(code)} if code >= 500:
            return f"server error {code}"
        case _:
            return "unexpected response"

print(interpret({"status": 200, "data": {"token": "abc123"}}))   # → authenticated, 6-character token
print(interpret({"status": 403}))                                # → access denied
print(interpret({"status": 502, "error": "bad gateway"}))        # → server error 502
print(interpret({"status": 200, "data": {}}))                    # → unexpected response
