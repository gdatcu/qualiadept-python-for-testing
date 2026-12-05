"""Challenge 1, pytest version: the scenario table becomes a list of pytest.param."""
import pytest

USERS = {
    "admin": {"password": "QaAdmin#2026", "active": True},
    "ana.popescu": {"password": "Parola#Ana1", "active": True},
    "former.employee": {"password": "Left#2024", "active": False},
}


def login_result(username, password):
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


@pytest.mark.parametrize(
    "username, password, expected",
    [pytest.param(u, p, e, id=case_id) for case_id, u, p, e in LOGIN_CASES],
)
def test_login_result(username, password, expected):
    assert login_result(username, password) == expected
