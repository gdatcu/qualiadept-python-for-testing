"""Challenge 1, pytest version: the order request, built and validated before sending."""
import pytest

BASE_URL = "https://simple-books-api.click"


def build_order_request(book_id, customer_name, token):
    if isinstance(book_id, bool) or not isinstance(book_id, int) or book_id < 1:
        raise ValueError(f"invalid bookId: {book_id!r}")
    if not isinstance(customer_name, str) or len(customer_name.strip()) < 2:
        raise ValueError(f"invalid customer name: {customer_name!r}")
    if not isinstance(token, str) or not token or " " in token:
        raise ValueError("missing or invalid token")
    return {
        "method": "POST",
        "url": f"{BASE_URL}/orders",
        "headers": {"Authorization": f"Bearer {token}", "Content-Type": "application/json", "Accept": "application/json"},
        "json": {"bookId": book_id, "customerName": customer_name.strip()},
    }


def test_valid_request():
    request = build_order_request(1, "  Ana Popescu ", "abc123")
    assert request["headers"]["Authorization"] == "Bearer abc123"
    assert request["json"] == {"bookId": 1, "customerName": "Ana Popescu"}


@pytest.mark.parametrize(
    "book_id, name, token",
    [(0, "Ana", "t"), (True, "Ana", "t"), ("1", "Ana", "t"), (1, "A", "t"), (1, "   ", "t"), (1, "Ana", ""), (1, "Ana", "ab c")],
    ids=["bookId-0", "bookId-bool", "bookId-text", "short-name", "blank-name", "empty-token", "token-with-space"],
)
def test_invalid_input_is_rejected(book_id, name, token):
    with pytest.raises(ValueError):
        build_order_request(book_id, name, token)
