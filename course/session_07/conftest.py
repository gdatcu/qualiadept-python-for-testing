"""The shared fixtures of the whole test suite (Sessions 6–7)."""
import json
from pathlib import Path

import pytest

from src.qa_utils.auth import AuthService
from src.qa_utils.config import load_config

DATA_DIR = Path(__file__).parent / "data"


def pytest_addoption(parser):
    parser.addoption(
        "--env", action="store", default=None,
        help="Test environment: dev, staging or prod (default: QA_ENV or staging)",
    )
    parser.addoption(
        "--api-mode", action="store", default="fake", choices=("fake", "live"),
        help="fake = the local simulated API, no network (default); live = the real Simple Books API",
    )


@pytest.fixture(scope="session")
def config(request):
    """The environment configuration, loaded ONCE per session."""
    return load_config(env=request.config.getoption("--env"))


@pytest.fixture(scope="session")
def users_data():
    """The test users, read from data/users.json."""
    with open(DATA_DIR / "users.json", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture
def writable_env(config):
    """Stops tests that change data on protected environments (prod or read_only)."""
    if config.is_production or config.read_only:
        pytest.skip(f"Environment {config.name!r} is protected: tests that change data do not run here")
    return config


@pytest.fixture
def auth_service(users_data):
    """A NEW authentication service for every test, with the test users."""
    service = AuthService()
    for user in users_data:
        service.register(**user)
    return service


@pytest.fixture
def admin_session(auth_service):
    """A logged-in administrator: setup = login, teardown = logout."""
    token = auth_service.login("Admin", "QaAdmin#2026")
    yield token
    auth_service.logout(token)


@pytest.fixture
def make_user(auth_service):
    """A factory of temporary users: deletes all of them at the end of the test."""
    created = []

    def _make_user(username, password="Temporary#123", role="ESS"):
        user = auth_service.register(username, password, role)
        created.append(user.username)
        return user

    yield _make_user
    for username in created:
        auth_service.delete_user(username)
