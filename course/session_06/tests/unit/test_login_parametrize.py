"""Testing login with parametrization (Session 6, Chapter 5)."""
import pytest

from src.qa_utils.auth import AuthError, validate_password


@pytest.mark.parametrize("username", ["Admin", "admin", "ADMIN", "  Admin  "])
def test_username_ignores_case_and_spaces(auth_service, username):
    token = auth_service.login(username, "QaAdmin#2026")
    assert auth_service.whoami(token) == "admin"


@pytest.mark.parametrize(
    "username, password, expected_code",
    [
        ("Admin", "qaadmin#2026", "INVALID_CREDENTIALS"),
        ("nobody", "Anything#123", "INVALID_CREDENTIALS"),
        ("", "QaAdmin#2026", "REQUIRED"),
        ("Admin", "", "REQUIRED"),
        ("former.employee", "Left#2024", "INACTIVE"),
    ],
    ids=["password-wrong-case", "unknown-user", "empty-user", "empty-password", "inactive-account"],
)
def test_login_is_rejected(auth_service, username, password, expected_code):
    with pytest.raises(AuthError) as exc_info:
        auth_service.login(username, password)
    assert exc_info.value.code == expected_code


@pytest.mark.parametrize(
    "password, is_valid",
    [
        pytest.param("Scurta#1", True, id="exactly-8-chars"),
        pytest.param("Scurt#1", False, id="7-chars"),
        pytest.param("faramajuscula#1", False, id="no-uppercase"),
        pytest.param("FARAMINUSCULA#1", False, id="no-lowercase"),
        pytest.param("FaraCifra#", False, id="no-digit"),
        pytest.param("Pässword#2026", True, id="with-diacritics",
                     marks=pytest.mark.xfail(reason="BUG-142: passwords with diacritics are rejected")),
    ],
)
def test_password_rules(password, is_valid):
    if is_valid:
        validate_password(password)        # must not raise any exception
    else:
        with pytest.raises(ValueError):
            validate_password(password)
