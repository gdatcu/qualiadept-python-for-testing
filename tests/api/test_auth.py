"""Authentication: client registration and the Bearer token (Session 7, Chapter 3)."""
import uuid

import pytest

pytestmark = pytest.mark.api


def unique_email():
    return f"qa.{uuid.uuid4().hex[:12]}@example.com"


@pytest.mark.security
def test_orders_require_a_token(api):
    response = api.list_orders()
    assert response.status_code == 401
    assert response.json() == {"error": "Missing Authorization header."}


@pytest.mark.security
def test_invalid_token_is_rejected(api):
    response = api.request("GET", "/orders", headers={"Authorization": "Bearer made-up-token"})
    assert response.status_code == 401
    assert response.json() == {"error": "Invalid bearer token."}


def test_register_returns_a_token(api):
    response = api.register_client("QualiAdept Python", unique_email())
    assert response.status_code == 201
    token = response.json()["accessToken"]
    assert isinstance(token, str) and len(token) >= 32


def test_same_email_cannot_register_twice(api):
    email = unique_email()
    assert api.register_client("QualiAdept Python", email).status_code == 201
    second = api.register_client("QualiAdept Python", email)
    assert second.status_code == 409
    assert "already registered" in second.json()["error"]


@pytest.mark.parametrize(
    "name, email, message",
    [
        ("Q", unique_email(), "Invalid or missing client name."),
        ("QualiAdept Python", "not-an-email", "Invalid or missing client email."),
    ],
    ids=["name-too-short", "invalid-email"],
)
def test_register_validation(api, name, email, message):
    response = api.register_client(name, email)
    assert response.status_code == 400
    assert response.json()["error"] == message


@pytest.mark.security
def test_orders_are_private_to_each_client(api, auth_api, order_factory):
    order_id = order_factory(book_id=3, customer_name="Ion Pop")
    other_token = api.register_client("Other client", unique_email()).json()["accessToken"]
    response = api.request("GET", f"/orders/{order_id}", headers={"Authorization": f"Bearer {other_token}"})
    assert response.status_code == 404            # not 200: another client's order does not "exist" for them
    assert auth_api.get_order(order_id).status_code == 200
