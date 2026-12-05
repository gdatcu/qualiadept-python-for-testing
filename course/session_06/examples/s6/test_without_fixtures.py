"""Anti-example: the same preparation, copied into every test (Session 6, Chapter 1)."""
import pytest

from src.qa_utils.auth import AuthError, AuthService


def test_admin_can_log_in():
    service = AuthService()
    service.register("Admin", "QaAdmin#2026", role="Admin")
    token = service.login("Admin", "QaAdmin#2026")
    assert service.whoami(token) == "admin"


def test_wrong_password_is_rejected():
    service = AuthService()
    service.register("Admin", "QaAdmin#2026", role="Admin")
    with pytest.raises(AuthError):
        service.login("Admin", "wrong-password")


def test_inactive_user_is_rejected():
    service = AuthService()
    service.register("former.employee", "Left#2024", active=False)
    with pytest.raises(AuthError):
        service.login("former.employee", "Left#2024")
