"""The fixtures for the REST API tests (Session 7)."""
import json
import os
import uuid
from pathlib import Path

import pytest
import requests

from src.api.client import SimpleBooksClient
from src.api.fake_simple_books import FakeSimpleBooksAPI

SCHEMAS_DIR = Path(__file__).resolve().parents[2] / "schemas"


@pytest.fixture(scope="session")
def api_session(request, config):
    """A single HTTP session for the whole run (reused connections)."""
    session = requests.Session()
    if request.config.getoption("--api-mode") == "fake":
        session.mount(config.api_base_url, FakeSimpleBooksAPI())
    yield session
    session.close()


@pytest.fixture(scope="session")
def api(api_session, config):
    """A client WITHOUT authentication, for the public endpoints."""
    return SimpleBooksClient(config.api_base_url, timeout=config.timeout, session=api_session)


@pytest.fixture(scope="session")
def api_token(api):
    """The access token: from QA_API_TOKEN or, if missing, a new client, registered once per session."""
    token = os.environ.get("QA_API_TOKEN")
    if token:
        return token
    response = api.register_client("QualiAdept Python", f"qa.{uuid.uuid4().hex[:12]}@example.com")
    assert response.status_code == 201, response.text
    return response.json()["accessToken"]


@pytest.fixture(scope="session")
def auth_api(api_session, config, api_token):
    """An authenticated client (Bearer token), on the same HTTP session."""
    return SimpleBooksClient(config.api_base_url, token=api_token, timeout=config.timeout, session=api_session)


@pytest.fixture
def order_factory(auth_api):
    """An order factory: deletes them all through the API at the end of the test."""
    created = []

    def _create(book_id=1, customer_name="Ana Popescu"):
        response = auth_api.create_order(book_id, customer_name)
        assert response.status_code == 201, response.text
        order_id = response.json()["orderId"]
        created.append(order_id)
        return order_id

    yield _create
    for order_id in created:
        auth_api.delete_order(order_id)      # 204, or 404 if the test already deleted it


@pytest.fixture(scope="session")
def schema():
    """Loads a JSON schema from the schemas/ folder, by name."""
    def _load(name):
        return json.loads((SCHEMAS_DIR / f"{name}.json").read_text(encoding="utf-8"))
    return _load
