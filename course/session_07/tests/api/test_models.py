"""Serialisation and deserialisation: from Python to JSON and back (Session 7, Chapter 5)."""
from datetime import timezone

import pytest

from src.api.models import Order, OrderRequest

pytestmark = pytest.mark.api


def test_order_request_uses_the_api_field_names():
    assert OrderRequest(1, "Ana Popescu").to_json() == {"bookId": 1, "customerName": "Ana Popescu"}


def test_order_round_trip(auth_api, order_factory):
    payload = OrderRequest(5, "Ioana Marin").to_json()
    response = auth_api.request("POST", "/orders", json=payload)
    order = Order.from_json(auth_api.get_order(response.json()["orderId"]).json())
    auth_api.delete_order(order.id)
    assert (order.book_id, order.customer_name) == (5, "Ioana Marin")
    assert order.created_at.tzinfo is timezone.utc
