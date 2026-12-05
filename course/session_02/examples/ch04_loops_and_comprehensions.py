"""Session 2 – the examples from Chapter 4 (run and verified)."""

# -------------------- Example 1 --------------------
statuses = [200, 200, 500, 201, 404]
errors = 0
for code in statuses:
    if code >= 400:
        errors += 1
print(f"{errors} errors out of {len(statuses)} requests")   # → 2 errors out of 5 requests

# Iterating over a dictionary: by key, by default
latencies_ms = {"/login": 120, "/orders": 870, "/search": 1430}
for endpoint, ms in latencies_ms.items():
    if ms > 1000:
        print(f"Slow endpoint: {endpoint} ({ms} ms)")   # → Slow endpoint: /search (1430 ms)

# range(): when you really need numbers
for page in range(1, 4):
    print(f"/api/orders?page={page}", end="  ")
print()
# → /api/orders?page=1  /api/orders?page=2  /api/orders?page=3

# -------------------- Example 2 --------------------
user_rows = ["Ion Popescu - Active", "Maria Ionescu - Inactive", "George Radu - Active"]

for index, row in enumerate(user_rows, start=1):
    print(f"Row #{index}: validating -> {row}")
# → Row #1: validating -> Ion Popescu - Active
# → Row #2: validating -> Maria Ionescu - Inactive
# → Row #3: validating -> George Radu - Active

# -------------------- Example 3 --------------------
expected_headers = ["ID", "Client", "Amount", "Status"]
displayed_headers = ["ID", "Client", "Total", "Status"]

differences = []
for position, (expected, found) in enumerate(zip(expected_headers, displayed_headers), start=1):
    if expected != found:
        differences.append(f"column {position}: expected '{expected}', found '{found}'")
print(differences)   # → ["column 3: expected 'Amount', found 'Total'"]

# -------------------- Example 4 --------------------
expected = ["ID", "Client", "Amount", "Status"]
displayed = ["ID", "Client", "Amount"]       # the Status column is missing from the UI!

print(all(a == b for a, b in zip(expected, displayed)))   # → True

# Python 3.10+: strict=True turns a length difference into an error
try:
    list(zip(expected, displayed, strict=True))
except ValueError as e:
    print("ValueError:", e)   # → ValueError: zip() argument 2 is shorter than argument 1

# -------------------- Example 5 --------------------
rows = ["--- header ---", "ORD-1 PAID", "ORD-2 PENDING", "--- total ---", "ORD-3 FAILED"]

for row in rows:
    if row.startswith("---"):
        continue                       # skip the decorative rows
    if row.endswith("FAILED"):
        print("First failed order:", row.split()[0])   # → First failed order: ORD-3
        break
else:
    print("No failed order")

# The same search on data without failures: the else branch runs
for row in ["ORD-7 PAID", "ORD-8 PAID"]:
    if row.endswith("FAILED"):
        break
else:
    print("No failed order")           # → No failed order

# -------------------- Example 6 --------------------
# We simulate a service that finishes the export on the 4th query
server_responses = iter(["QUEUED", "RUNNING", "RUNNING", "DONE"])

def export_status():
    return next(server_responses, "DONE")

attempts, max_attempts = 0, 10
status = export_status()
while status != "DONE" and attempts < max_attempts:
    attempts += 1
    print(f"Attempt {attempts}: {status}, waiting...")
    # in a real test: time.sleep(interval)
    status = export_status()

assert status == "DONE", f"The export did not finish after {max_attempts} attempts"
print(f"Export finished after {attempts} retries")
# → Attempt 1: QUEUED, waiting...
# → Attempt 2: RUNNING, waiting...
# → Attempt 3: RUNNING, waiting...
# → Export finished after 3 retries

# -------------------- Example 7 --------------------
api_products = [
    {"id": 101, "name": "Laptop Pro", "price": 1200, "in_stock": True},
    {"id": 102, "name": "Wireless Mouse", "price": 25, "in_stock": False},
    {"id": 103, "name": "4K Monitor", "price": 450, "in_stock": True},
    {"id": 104, "name": "USB-C Hub", "price": 45, "in_stock": True},
]

# 1. The classic version (4 lines)
available_names = []
for p in api_products:
    if p["in_stock"]:
        available_names.append(p["name"])

# 2. The same logic as a list comprehension (1 line)
available_names = [p["name"] for p in api_products if p["in_stock"]]
print(available_names)   # → ['Laptop Pro', '4K Monitor', 'USB-C Hub']

# 3. Prices above 50
print([p["price"] for p in api_products if p["price"] > 50])   # → [1200, 450]

# 4. Transformation without a filter: price with 19% VAT, rounded to 2 decimals
print([round(p["price"] * 1.19, 2) for p in api_products])     # → [1428.0, 29.75, 535.5, 53.55]

# -------------------- Example 8 --------------------
# The same products as in the previous example
api_products = [
    {"id": 101, "name": "Laptop Pro", "price": 1200, "in_stock": True},
    {"id": 102, "name": "Wireless Mouse", "price": 25, "in_stock": False},
    {"id": 103, "name": "4K Monitor", "price": 450, "in_stock": True},
    {"id": 104, "name": "USB-C Hub", "price": 45, "in_stock": True},
]

# dict comprehension: an id -> product index, for instant lookup
product_index = {p["id"]: p for p in api_products}
print(product_index[103]["name"])      # → 4K Monitor

# dict comprehension: inverting a code -> message mapping
messages = {404: "Not Found", 500: "Server Error"}
print({text: code for code, text in messages.items()})   # → {'Not Found': 404, 'Server Error': 500}

# set comprehension: the unique email domains in the test data
emails = ["ana@qa.ro", "dan@QA.ro", "ion@test.com", "eva@qa.ro"]
print(sorted({e.split("@")[1].lower() for e in emails}))   # → ['qa.ro', 'test.com']

# generator expression: like a comprehension, but without building the list in memory
print(sum(p["price"] for p in api_products if p["in_stock"]))   # → 1695

# -------------------- Example 9 --------------------
from collections import Counter, defaultdict

# Counter: the frequency of each value
codes = [200, 200, 500, 201, 200, 503, 500, 200]
frequencies = Counter(codes)
print(frequencies.most_common(2))      # → [(200, 4), (500, 2)]
print(frequencies[404])                # → 0

# Detecting duplicates: elements with a frequency greater than 1
imported_emails = ["ana@qa.ro", "dan@qa.ro", "ana@qa.ro", "eva@qa.ro", "dan@qa.ro"]
duplicates = sorted(e for e, n in Counter(imported_emails).items() if n > 1)
print(duplicates)                      # → ['ana@qa.ro', 'dan@qa.ro']

# defaultdict: grouping without setdefault() and without KeyError
requests_log = [("/login", 120), ("/orders", 870), ("/login", 95), ("/orders", 1430)]
by_endpoint = defaultdict(list)
for endpoint, ms in requests_log:
    by_endpoint[endpoint].append(ms)
print(dict(by_endpoint))               # → {'/login': [120, 95], '/orders': [870, 1430]}
print({ep: max(v) for ep, v in by_endpoint.items()})   # → {'/login': 120, '/orders': 1430}
