"""The first tests with fixtures: the authentication service (Session 6, Chapter 2)."""
import pytest

from src.qa_utils.auth import AuthError


@pytest.mark.smoke
def test_admin_can_log_in(auth_service):
    token = auth_service.login("Admin", "QaAdmin#2026")
    assert auth_service.whoami(token) == "admin"


@pytest.mark.smoke
def test_wrong_password_is_rejected(auth_service):
    with pytest.raises(AuthError) as exc_info:
        auth_service.login("Admin", "wrong-password")
    assert exc_info.value.code == "INVALID_CREDENTIALS"


def test_admin_session_is_active(auth_service, admin_session):
    assert auth_service.whoami(admin_session) == "admin"


def test_temporary_user_can_log_in(auth_service, make_user):
    user = make_user("temporary.tester")
    token = auth_service.login(user.username, "Temporary#123")
    assert auth_service.whoami(token) == "temporary.tester"


@pytest.mark.security
def test_account_locks_after_three_failures(auth_service):
    for _ in range(2):
        with pytest.raises(AuthError):
            auth_service.login("ana.popescu", "Wrong#123")
    with pytest.raises(AuthError) as exc_info:
        auth_service.login("ana.popescu", "Wrong#123")
    assert exc_info.value.code == "LOCKED"
