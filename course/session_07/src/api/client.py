"""The framework's HTTP client for the Simple Books API (Session 7)."""
import requests

DEFAULT_TIMEOUT = 10


class SimpleBooksClient:
    """A thin layer over requests: the base URL, the timeout and the token live in a single place."""

    def __init__(self, base_url: str, token: str | None = None, timeout: float = DEFAULT_TIMEOUT,
                 session: requests.Session | None = None):
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.timeout = timeout
        self.session = session or requests.Session()

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        kwargs.setdefault("timeout", self.timeout)
        headers = {"Accept": "application/json", **kwargs.pop("headers", {})}
        if self.token and "Authorization" not in headers:
            headers["Authorization"] = f"Bearer {self.token}"
        return self.session.request(method, f"{self.base_url}{path}", headers=headers, **kwargs)

    # --- public endpoints
    def status(self):
        return self.request("GET", "/status")

    def list_books(self, book_type=None, limit=None):
        params = {k: v for k, v in {"type": book_type, "limit": limit}.items() if v is not None}
        return self.request("GET", "/books", params=params)

    def get_book(self, book_id):
        return self.request("GET", f"/books/{book_id}")

    def register_client(self, name: str, email: str):
        return self.request("POST", "/api-clients/", json={"clientName": name, "clientEmail": email})

    # --- endpoints that require authentication
    def create_order(self, book_id, customer_name):
        return self.request("POST", "/orders", json={"bookId": book_id, "customerName": customer_name})

    def list_orders(self):
        return self.request("GET", "/orders")

    def get_order(self, order_id):
        return self.request("GET", f"/orders/{order_id}")

    def update_order(self, order_id, customer_name):
        return self.request("PATCH", f"/orders/{order_id}", json={"customerName": customer_name})

    def delete_order(self, order_id):
        return self.request("DELETE", f"/orders/{order_id}")
