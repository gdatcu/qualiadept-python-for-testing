# Starter code – Challenge 1
BASE_URL = "https://simple-books-api.click"


def build_order_request(book_id, customer_name, token):
    """Returns the HTTP request for placing an order:
    {"method": ..., "url": ..., "headers": {...}, "json": {...}}.
    Raises ValueError for invalid data, before anything is sent over the network."""
    pass


# Solution to Challenge 1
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


# Verification tests – Challenge 1
request = build_order_request(1, "  Ana Popescu ", "abc123")
assert request == {
    "method": "POST",
    "url": "https://simple-books-api.click/orders",
    "headers": {"Authorization": "Bearer abc123", "Content-Type": "application/json", "Accept": "application/json"},
    "json": {"bookId": 1, "customerName": "Ana Popescu"},
}, f"wrong request: {request}"
assert build_order_request(6, "Ion", "t0k3n")["json"] == {"bookId": 6, "customerName": "Ion"}
invalid = [(0, "Ana", "t"), (-3, "Ana", "t"), (True, "Ana", "t"), ("1", "Ana", "t"), (1, "A", "t"),
           (1, "   ", "t"), (1, None, "t"), (1, "Ana", ""), (1, "Ana", "ab c"), (1, "Ana", None)]
for args in invalid:
    try:
        build_order_request(*args)
        raise RuntimeError(f"ValueError expected for {args}")
    except ValueError:
        pass
print("Challenge 1: all tests passed")   # → Challenge 1: all tests passed
