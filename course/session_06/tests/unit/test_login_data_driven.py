"""Data-driven tests: the login cases come from data/login_cases.json (Chapter 5)."""
import json
from pathlib import Path

import pytest

from src.qa_utils.auth import AuthError

CASES_FILE = Path(__file__).resolve().parents[2] / "data" / "login_cases.json"


def load_login_cases():
    cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    return [
        pytest.param(c["username"], c["password"], c["expected"], id=c["id"])
        for c in cases
    ]


@pytest.mark.regression
@pytest.mark.parametrize("username, password, expected", load_login_cases())
def test_login_from_data_file(auth_service, username, password, expected):
    if expected == "OK":
        token = auth_service.login(username, password)
        assert auth_service.whoami(token) == username.strip().lower()
    else:
        with pytest.raises(AuthError) as exc_info:
            auth_service.login(username, password)
        assert exc_info.value.code == expected
