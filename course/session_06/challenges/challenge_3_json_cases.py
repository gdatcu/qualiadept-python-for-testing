# Starter code – Challenge 3
import json

ALLOWED_RESULTS = {"OK", "REQUIRED", "INVALID_CREDENTIALS", "INACTIVE", "LOCKED"}
REQUIRED_KEYS = ("id", "username", "password", "expected")


def load_cases(json_text):
    """Returns [(id, username, password, expected), ...] or raises ValueError."""
    pass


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
