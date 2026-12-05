"""Demo: the teardown runs even when the test fails (this test fails ON PURPOSE)."""
import pytest

from src.qa_utils.auth import AuthService


@pytest.fixture
def temp_account():
    service = AuthService()
    service.register("demo.user", "Demo#2026")
    yield service
    service.delete_user("demo.user")          # runs even after a failed test


def test_intentionally_failing(temp_account):
    token = temp_account.login("demo.user", "Demo#2026")
    assert temp_account.whoami(token) == "other.user", "this test fails on purpose"
