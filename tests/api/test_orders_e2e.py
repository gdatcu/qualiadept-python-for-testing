"""The full flow of an order: create, read, update, delete (Session 7, Chapter 6)."""
import pytest

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_order_lifecycle(auth_api):
    created = auth_api.create_order(1, "Ana Popescu")
    assert created.status_code == 201
    order_id = created.json()["orderId"]

    order = auth_api.get_order(order_id).json()
    assert (order["bookId"], order["customerName"], order["quantity"]) == (1, "Ana Popescu", 1)

    assert auth_api.update_order(order_id, "Ana Ionescu").status_code == 204
    assert auth_api.get_order(order_id).json()["customerName"] == "Ana Ionescu"

    deleted = auth_api.delete_order(order_id)
    assert deleted.status_code == 204
    assert deleted.text == ""                       # 204 No Content: no body

    missing = auth_api.get_order(order_id)
    assert missing.status_code == 404
    assert missing.json() == {"error": f"No order with id {order_id}."}


def test_new_order_appears_in_the_list(auth_api, order_factory):
    order_id = order_factory(book_id=4, customer_name="Maria Ionescu")
    ids = [o["id"] for o in auth_api.list_orders().json()]
    assert order_id in ids


@pytest.mark.parametrize(
    "payload, status, message",
    [
        ({"customerName": "Ana Popescu"}, 400, "Invalid or missing bookId."),
        ({"bookId": 999, "customerName": "Ana Popescu"}, 400, "Invalid or missing bookId."),
        ({"bookId": 1}, 400, "Invalid or missing customer name."),
        ({"bookId": 1, "customerName": "A"}, 400, "Invalid or missing customer name."),
        ({"bookId": 2, "customerName": "Ana Popescu"}, 404, "This book is not in stock. Try again later."),
    ],
    ids=["no-bookId", "unknown-book", "no-name", "name-1-char", "book-out-of-stock"],
)
def test_order_validation(auth_api, payload, status, message):
    response = auth_api.request("POST", "/orders", json=payload)
    assert response.status_code == status
    assert response.json() == {"error": message}


def test_put_is_not_supported(auth_api, order_factory):
    order_id = order_factory()
    response = auth_api.request("PUT", f"/orders/{order_id}", json={"customerName": "Other Name"})
    assert response.status_code == 404
