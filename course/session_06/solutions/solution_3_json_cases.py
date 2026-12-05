# Starter code – Challenge 3
import json

ALLOWED_RESULTS = {"OK", "REQUIRED", "INVALID_CREDENTIALS", "INACTIVE", "LOCKED"}
REQUIRED_KEYS = ("id", "username", "password", "expected")


def load_cases(json_text):
    """Returns [(id, username, password, expected), ...] or raises ValueError."""
    pass


# Solution to Challenge 3
def load_cases(json_text):
    data = json.loads(json_text)
    cases, seen = [], set()
    for i, item in enumerate(data, start=1):
        missing = [k for k in REQUIRED_KEYS if k not in item]
        if missing:
            raise ValueError(f"case {i}: missing key {missing[0]!r}")
        case_id = item["id"]
        if case_id in seen:
            raise ValueError(f"case {i}: ID {case_id!r} is repeated")
        if not case_id.isascii() or " " in case_id:
            raise ValueError(f"case {i}: ID {case_id!r} must be ASCII, without spaces")
        if item["expected"] not in ALLOWED_RESULTS:
            raise ValueError(f"case {i}: unknown result {item['expected']!r}")
        seen.add(case_id)
        cases.append((case_id, item["username"], item["password"], item["expected"]))
    return cases


# Verification tests – Challenge 3
good = '[{"id": "admin-valid", "username": "Admin", "password": "QaAdmin#2026", "expected": "OK"},' \
       ' {"id": "empty-password", "username": "Admin", "password": "", "expected": "REQUIRED"}]'
assert load_cases(good) == [("admin-valid", "Admin", "QaAdmin#2026", "OK"),
                            ("empty-password", "Admin", "", "REQUIRED")]
bad_files = {
    "missing key": '[{"id": "x", "username": "Admin", "expected": "OK"}]',
    "duplicate id": '[{"id": "x", "username": "a", "password": "b", "expected": "OK"},'
                    ' {"id": "x", "username": "c", "password": "d", "expected": "OK"}]',
    "id with accents": '[{"id": "pässword-empty", "username": "a", "password": "", "expected": "REQUIRED"}]',
    "unknown result": '[{"id": "x", "username": "a", "password": "b", "expected": "SUCCESS"}]',
}
for problem, text in bad_files.items():
    try:
        load_cases(text)
        raise AssertionError(f"ValueError expected for: {problem}")
    except ValueError:
        pass
print("Challenge 3: all tests passed")   # → Challenge 3: all tests passed
