# Starter code – Challenge 1
USERS = {
    "admin": {"password": "QaAdmin#2026", "active": True},
    "ana.popescu": {"password": "Parola#Ana1", "active": True},
    "former.employee": {"password": "Left#2024", "active": False},
}


def login_result(username, password):
    """Returns "OK" or the error code: REQUIRED, INVALID_CREDENTIALS, INACTIVE."""
    key = (username or "").strip().lower()
    if not key or not password:
        return "REQUIRED"
    user = USERS.get(key)
    if user is None:
        return "INVALID_CREDENTIALS"
    if not user["active"]:
        return "INACTIVE"
    if user["password"] != password:
        return "INVALID_CREDENTIALS"
    return "OK"


# Fill in the scenario table: (id, username, password, expected_result)
LOGIN_CASES = [
    ("admin-valid", "Admin", "QaAdmin#2026", "OK"),
    # add at least 7 more scenarios
]


# Solution to Challenge 1
LOGIN_CASES = [
    ("admin-valid", "Admin", "QaAdmin#2026", "OK"),
    ("username-uppercase", "ADMIN", "QaAdmin#2026", "OK"),
    ("username-with-spaces", "  admin  ", "QaAdmin#2026", "OK"),
    ("ess-valid", "ana.popescu", "Parola#Ana1", "OK"),
    ("password-wrong-case", "Admin", "qaadmin#2026", "INVALID_CREDENTIALS"),
    ("unknown-user", "nobody", "Anything#123", "INVALID_CREDENTIALS"),
    ("empty-username", "", "QaAdmin#2026", "REQUIRED"),
    ("empty-password", "Admin", "", "REQUIRED"),
    ("both-empty", "", "", "REQUIRED"),
    ("inactive-account", "former.employee", "Left#2024", "INACTIVE"),
]
print(len(LOGIN_CASES), "scenarios")   # → 10 scenarios


# Verification tests – Challenge 1
ids = [case[0] for case in LOGIN_CASES]
assert len(LOGIN_CASES) >= 8, "you need at least 8 scenarios"
assert len(ids) == len(set(ids)), "the IDs must be unique"
assert all(case_id.isascii() and " " not in case_id for case_id in ids), "short IDs, no accents or spaces"
assert {case[3] for case in LOGIN_CASES} >= {"OK", "REQUIRED", "INVALID_CREDENTIALS", "INACTIVE"}, "cover every result"
assert any(case[1].strip().isupper() and case[3] == "OK" for case in LOGIN_CASES), "missing an uppercase username"
assert any(case[1] != case[1].strip() and case[3] == "OK" for case in LOGIN_CASES), "missing a username with spaces"
assert any(case[2].lower() == "qaadmin#2026" and case[2] != "QaAdmin#2026" for case in LOGIN_CASES), "missing the wrong-case password"
for case_id, username, password, expected in LOGIN_CASES:
    actual = login_result(username, password)
    assert actual == expected, f"{case_id}: expected {expected}, got {actual}"
print("Challenge 1: all tests passed")   # → Challenge 1: all tests passed
