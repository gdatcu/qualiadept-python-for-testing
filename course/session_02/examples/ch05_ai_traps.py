"""Session 2 – the examples from Chapter 5 (run and verified)."""

# -------------------- Example 1 --------------------
# We want to remove ALL the tests marked as "skip"
tests = ["t1:skip", "t2:skip", "t3:run", "t4:skip", "t5:skip", "t6:run"]
for t in tests:
    if t.endswith(":skip"):
        tests.remove(t)
print(tests)    # → ['t2:skip', 't3:run', 't5:skip', 't6:run']

# Correct: we build a NEW, filtered list
tests = ["t1:skip", "t2:skip", "t3:run", "t4:skip", "t5:skip", "t6:run"]
tests = [t for t in tests if not t.endswith(":skip")]
print(tests)    # → ['t3:run', 't6:run']

# -------------------- Example 2 --------------------
users = [
    {"id": 1, "email": "ana@qa.ro", "role": "admin"},
    {"id": 2, "mail": "dan@qa.ro", "role": "viewer"},   # field renamed by the backend!
]

# The fragile version: emails = [u["email"] for u in users]  -> KeyError: 'email'
# The defensive version: we report exactly which records break the schema
without_email = [u["id"] for u in users if "email" not in u]
print(f"Records without the 'email' field: {without_email}")   # → Records without the 'email' field: [2]

# -------------------- Example 3 --------------------
permissions = {"write:tests", "read:reports", "run:ci"}

# Fragile: list(permissions)[0] can be any of them, from one run to the next
# Stable: if you need an order, you choose it explicitly
print(sorted(permissions)[0])             # → read:reports
print("run:ci" in permissions)            # → True

# -------------------- Example 4 --------------------
def check_prices(products):
    return all(p["price"] > 0 for p in products)

def check_prices_strict(products):
    return len(products) > 0 and all(p["price"] > 0 for p in products)

print(check_prices([]), check_prices_strict([]))                       # → True False
print(check_prices([{"price": 10}]), check_prices_strict([{"price": 10}]))  # → True True
