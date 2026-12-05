"""Session 2 – the examples from Chapter 1 (run and verified)."""

# -------------------- Example 1 --------------------
# A quick look: how the 4 collections live in automated tests
test_environments = ["staging", "uat", "production"]            # list: ordered and mutable
db_coordinates = ("db.test.local", 5432)                        # tuple: ordered and immutable
user_payload = {"id": 42, "role": "admin", "active": True}      # dict: key → value (JSON)
permissions = {"read:reports", "write:tests", "run:ci"}         # set: unique elements

for name, collection in [("list", test_environments), ("tuple", db_coordinates),
                         ("dict", user_payload), ("set", permissions)]:
    print(f"{name:<6} {type(collection).__name__:<6} {len(collection)} elements")
# → list   list   3 elements
# → tuple  tuple  2 elements
# → dict   dict   3 elements
# → set    set    3 elements

# -------------------- Example 2 --------------------
# Declaring a list of smoke tests
smoke_tests = ["test_login", "test_checkout", "test_logout"]

# 1. Adding a new test to the suite
smoke_tests.append("test_password_reset")

# 2. Accessing elements: zero-based and negative indexing
print(smoke_tests[0])     # → test_login
print(smoke_tests[-1])    # → test_password_reset

# 3. Slicing: the same syntax as for strings (Session 1)
print(smoke_tests[0:2])   # → ['test_login', 'test_checkout']

# 4. Removing elements
smoke_tests.remove("test_logout")       # by value
last = smoke_tests.pop()                # removes and returns the last element
print(last)               # → test_password_reset

# 5. Sorting in place (modifies the original list)
smoke_tests.sort()
print(smoke_tests)        # → ['test_checkout', 'test_login']

# -------------------- Example 3 --------------------
orders = [
    {"id": "ORD-3", "total": 120.5, "created": "2026-03-02"},
    {"id": "ORD-1", "total": 980.0, "created": "2026-03-01"},
    {"id": "ORD-2", "total": 45.9,  "created": "2026-03-03"},
]

# sorted() returns a NEW list; the original stays unchanged
by_total = sorted(orders, key=lambda o: o["total"], reverse=True)
print([o["id"] for o in by_total])            # → ['ORD-1', 'ORD-3', 'ORD-2']

# ISO dates (YYYY-MM-DD) also sort correctly as text
by_date = sorted(orders, key=lambda o: o["created"])
print([o["id"] for o in by_date])             # → ['ORD-1', 'ORD-3', 'ORD-2']

# Checking that the UI shows the orders sorted by total, descending
totals_in_ui = [980.0, 120.5, 45.9]
assert totals_in_ui == sorted(totals_in_ui, reverse=True)
print("The UI sorting is correct")            # → The UI sorting is correct

# -------------------- Example 4 --------------------
base_data = ["admin", "editor"]
test_data = base_data           # NOT a copy: a second label on the same list
test_data.append("guest")
print(base_data)                # → ['admin', 'editor', 'guest']
print(test_data is base_data)   # → True

# Shallow copy: a new list with the same elements
copy_ = base_data.copy()        # equivalent: list(base_data) or base_data[:]
copy_.append("auditor")
print(base_data)                # → ['admin', 'editor', 'guest']
print(copy_)                    # → ['admin', 'editor', 'guest', 'auditor']

# -------------------- Example 5 --------------------
import copy

template = {"user": "ana", "roles": ["tester"]}
shallow = template.copy()
deep = copy.deepcopy(template)

shallow["roles"].append("admin")    # modifies the SHARED inner list
print(template["roles"])            # → ['tester', 'admin']
print(deep["roles"])                # → ['tester']

# -------------------- Example 6 --------------------
wrong = [[]] * 3
wrong[0].append("FAIL")
print(wrong)                    # → [['FAIL'], ['FAIL'], ['FAIL']]

right = [[] for _ in range(3)]
right[0].append("FAIL")
print(right)                    # → [['FAIL'], [], []]

# -------------------- Example 7 --------------------
# Fixed server coordinates (host, port)
STAGING_SERVER = ("10.0.4.15", 8080)

# Unpacking a tuple into variables
host, port = STAGING_SERVER
print(f"Connecting to {host} on port {port}...")   # → Connecting to 10.0.4.15 on port 8080...

# Test data for a login: (email, password, expected HTTP status)
login_scenarios = [
    ("valid_user@qa.com", "Password123!", 200),
    ("blocked_user@qa.com", "Password123!", 403),
    ("invalid_user@qa.com", "Wrong", 401),
]
for email, password, expected_status in login_scenarios:
    print(f"Testing {email:<22} -> expecting HTTP {expected_status}")
# → Testing valid_user@qa.com      -> expecting HTTP 200
# → Testing blocked_user@qa.com    -> expecting HTTP 403
# → Testing invalid_user@qa.com    -> expecting HTTP 401

# Trying to modify a tuple
try:
    STAGING_SERVER[1] = 9090
except TypeError as e:
    print("TypeError -", e)   # → TypeError - 'tuple' object does not support item assignment

# -------------------- Example 8 --------------------
log_row = ("2026-03-14", "ERROR", "/api/v1/orders", "timeout", "retry=3")
date, level, *details = log_row
print(level, details)     # → ERROR ['/api/v1/orders', 'timeout', 'retry=3']

# A one-element tuple needs a comma!
single = ("smoke",)
not_a_tuple = ("smoke")
print(type(single).__name__, type(not_a_tuple).__name__)   # → tuple str

# -------------------- Example 9 --------------------
# An API response, represented as a Python dictionary
api_response = {
    "status": "success",
    "data": {
        "user_id": 9921,
        "username": "qa_master",
        "email": "master@qualiadept.ro",
        "roles": ["tester", "admin"],
    },
    "meta": {"request_duration_ms": 48.2},
}

# 1. Accessing nested values
print(api_response["data"]["user_id"])         # → 9921
print(api_response["data"]["roles"][0])        # → tester

# 2. Defensive access with .get(): a default value instead of KeyError
print(api_response["data"].get("avatar_url", "https://default.avatar/png"))  # → https://default.avatar/png
print(api_response.get("missing_key"))         # → None

# 3. Iterating over keys and values
for key, value in api_response["data"].items():
    print(f"{key:<9} = {value}")
# → user_id   = 9921
# → username  = qa_master
# → email     = master@qualiadept.ro
# → roles     = ['tester', 'admin']

# -------------------- Example 10 --------------------
response = {"user": {"id": 7, "name": "Ana"}}     # the "token" field is missing

try:
    token = response["user"]["token"]
except KeyError as e:
    print("KeyError:", e)          # → KeyError: 'token'

# The defensive version, with a message that says exactly what is missing
user = response.get("user", {})
missing = [field for field in ("id", "name", "token") if field not in user]
print("Missing fields:", missing)  # → Missing fields: ['token']

# -------------------- Example 11 --------------------
valid_payload = {"title": "Clean Code", "author": "R. Martin", "available": True}

# The | operator (Python 3.9+) merges dictionaries and returns a NEW one
payload_without_title = valid_payload | {"title": ""}
print(payload_without_title["title"] == "", valid_payload["title"])   # → True Clean Code

# update() modifies the dictionary in place
config = {"base_url": "https://staging.qualiadept.eu", "timeout": 5}
config.update({"timeout": 10, "retries": 3})
print(config)    # → {'base_url': 'https://staging.qualiadept.eu', 'timeout': 10, 'retries': 3}

# setdefault(): creates the key only if it does not exist, then returns it
errors_per_page = {}
errors_per_page.setdefault("/login", []).append("disabled button")
errors_per_page.setdefault("/login", []).append("missing message")
print(errors_per_page)   # → {'/login': ['disabled button', 'missing message']}

# Key order is preserved (Python 3.7+), but equality IGNORES order
print({"a": 1, "b": 2} == {"b": 2, "a": 1})   # → True

# -------------------- Example 12 --------------------
# 1. Automatically removing duplicates from a dropdown
dropdown_options = ["Romania", "Germany", "France", "Romania", "Germany", "Spain"]
unique_countries = set(dropdown_options)
print(len(dropdown_options), len(unique_countries))   # → 6 4
print(sorted(unique_countries))                        # → ['France', 'Germany', 'Romania', 'Spain']

# 2. Set operations used in assertions
expected_links = {"Home", "Courses", "Practice", "Profile", "Logout"}
links_in_ui = {"Home", "Courses", "Profile", "Logout", "Beta"}

print(expected_links - links_in_ui)        # → {'Practice'}
print(links_in_ui - expected_links)        # → {'Beta'}
print(len(expected_links & links_in_ui))   # → 4
print(sorted(expected_links ^ links_in_ui))   # → ['Beta', 'Practice']
