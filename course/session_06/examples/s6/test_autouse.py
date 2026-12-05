"""Demo: an autouse fixture isolates the tests from your computer's settings."""
import pytest

from src.qa_utils.config import resolve_env


@pytest.fixture(autouse=True)
def no_env_from_my_machine(monkeypatch):
    monkeypatch.delenv("QA_ENV", raising=False)


def test_default_env_is_staging():
    assert resolve_env() == "staging"


def test_cli_value_still_wins():
    assert resolve_env("dev") == "dev"
