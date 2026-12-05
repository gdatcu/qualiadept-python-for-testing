"""A test double for the Simple Books API: it runs in memory, with no network.

Its responses, status codes and error messages mimic the real API
https://simple-books-api.click (verified in December 2026). It is mounted on a requests session:

    session.mount("https://simple-books-api.click", FakeSimpleBooksAPI())
"""
import copy
import json
import re
import secrets
import string
import time
from urllib.parse import parse_qs, urlsplit

from requests.adapters import BaseAdapter
from requests.models import Response
from requests.structures import CaseInsensitiveDict

_META = {"entityType": "BOOK", "timestamp": 1752239490804, "created": "2025-07-11T13:11:30.804Z", "SK": "METADATA"}
BOOKS = [
    {"id": 1, "name": "The Russian", "type": "fiction", "available": True, "isbn": "1780899475",
     "author": "James Patterson and James O. Born", "price": 12.98, "current-stock": 12},
    {"id": 3, "name": "The Vanishing Half", "type": "fiction", "available": True,
     "author": "Brit Bennett", "price": 16.2, "current-stock": 987},
    {"id": 4, "name": "The Midnight Library", "type": "fiction", "available": True,
     "author": "Matt Haig", "price": 15.6, "current-stock": 87},
    {"id": 6, "name": "Viscount Who Loved Me", "type": "fiction", "available": True,
     "author": "Julia Quinn", "price": 15.6, "current-stock": 1021},
    {"id": 2, "name": "Just as I Am", "type": "non-fiction", "available": False,
     "author": "Cicely Tyson", "price": 20.33, "current-stock": 0},
    {"id": 5, "name": "Untamed", "type": "non-fiction", "available": True,
     "author": "Glennon Doyle", "price": 15.5, "current-stock": 20},
]
NOT_FOUND = "The resource could not be found. Check your endpoint and request method."
EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_ID_CHARS = string.ascii_letters + string.digits + "_-"


class FakeSimpleBooksAPI(BaseAdapter):
    def __init__(self, latency: float = 0.0):
        super().__init__()
        self.latency = latency
        self.books = copy.deepcopy(BOOKS)
        self.clients = {}          # email -> token
        self.orders = {}           # order_id -> the order (+ its owner)
        self.calls = []            # the request log: (method, path)

    # ---------------------------------------------------------------- transport
    def send(self, request, **kwargs):
        if self.latency:
            time.sleep(self.latency)
        url = urlsplit(request.url)
        path = url.path.rstrip("/") or "/"
        self.calls.append((request.method, path))
        body = None
        if request.body:
            raw = request.body.decode("utf-8") if isinstance(request.body, bytes) else request.body
            try:
                body = json.loads(raw)
            except ValueError:
                body = None
        status, payload = self._route(request.method, path, parse_qs(url.query), body,
                                      request.headers.get("Authorization"))
        return self._response(request, status, payload)

    def close(self):
        pass

    @staticmethod
    def _response(request, status, payload):
        r = Response()
        r.status_code = status
        r.request = request
        r.url = request.url
        r.reason = {200: "OK", 201: "Created", 204: "No Content", 400: "Bad Request", 401: "Unauthorized",
                    404: "Not Found", 409: "Conflict"}.get(status, "")
        r.headers = CaseInsensitiveDict()
        if payload is None:
            r._content = b""
        else:
            r._content = json.dumps(payload, separators=(",", ":")).encode("utf-8")
            r.headers["Content-Type"] = "application/json"
        r.headers["Content-Length"] = str(len(r._content))
        r.encoding = "utf-8"
        return r

    # ---------------------------------------------------------------- routes
    def _route(self, method, path, query, body, auth):
        if method == "GET" and path == "/":
            return 200, {"message": "Welcome to the Simple Books API."}
        if method == "GET" and path == "/status":
            return 200, {"status": "OK"}
        if method == "GET" and path == "/books":
            return self._list_books(query)
        m = re.fullmatch(r"/books/([^/]+)", path)
        if method == "GET" and m:
            return self._get_book(m.group(1))
        if method == "POST" and path == "/api-clients":
            return self._register(body or {})
        if path == "/orders" or path.startswith("/orders/"):
            return self._orders(method, path, body or {}, auth)
        return 404, {"error": NOT_FOUND}

    def _list_books(self, query):
        books = self.books
        if "type" in query:
            book_type = query["type"][0]
            if book_type not in ("fiction", "non-fiction"):
                return 400, {"error": "Invalid value for query parameter 'type'. Must be one of: fiction, non-fiction."}
            books = [b for b in books if b["type"] == book_type]
        if "limit" in query:
            try:
                limit = int(query["limit"][0])
            except ValueError:
                limit = None                       # the real API ignores a non-numeric limit
            if limit is not None:
                if limit < 1:
                    return 400, {"error": "Invalid value for query parameter 'limit'. Must be greater than 0."}
                if limit > 20:
                    return 400, {"error": "Invalid value for query parameter 'limit'. Cannot be greater than 20."}
                books = books[:limit]
        return 200, [{k: b[k] for k in ("id", "name", "type", "available")} for b in books]

    def _get_book(self, raw_id):
        if not raw_id.isdigit():
            return 400, {"error": "The book id must be a number."}
        book = next((b for b in self.books if b["id"] == int(raw_id)), None)
        if book is None:
            return 404, {"error": f"No book with id {raw_id}"}
        detail = {**_META, **book, "PK": f"BOOK#{book['id']}", "GSI1PK": f"TYPE#{book['type']}", "GSI1SK": f"BOOK#{book['id']}"}
        return 200, detail

    def _register(self, body):
        name, email = body.get("clientName"), body.get("clientEmail")
        if not isinstance(name, str) or len(name) < 2:
            return 400, {"error": "Invalid or missing client name."}
        if not isinstance(email, str) or not EMAIL.match(email):
            return 400, {"error": "Invalid or missing client email."}
        if email in self.clients:
            return 409, {"error": "API client already registered. Try a different email."}
        token = secrets.token_hex(32)
        self.clients[email] = token
        return 201, {"accessToken": token}

    def _orders(self, method, path, body, auth):
        if not auth:
            return 401, {"error": "Missing Authorization header."}
        token = auth[7:] if auth.startswith("Bearer ") else ""
        if token not in self.clients.values():
            return 401, {"error": "Invalid bearer token."}
        mine = {oid: o for oid, o in self.orders.items() if o["_owner"] == token}
        public = lambda o: {k: v for k, v in o.items() if k != "_owner"}
        if path == "/orders":
            if method == "GET":
                return 200, [public(o) for o in mine.values()]
            if method == "POST":
                return self._create_order(body, token)
            return 404, {"error": NOT_FOUND}
        order_id = path.split("/", 2)[2]
        if method not in ("GET", "PATCH", "DELETE"):
            return 404, {"error": NOT_FOUND}
        if order_id not in mine:
            return 404, {"error": f"No order with id {order_id}."}
        if method == "GET":
            return 200, public(mine[order_id])
        if method == "PATCH":
            name = body.get("customerName")
            if not isinstance(name, str) or len(name) < 2:
                return 400, {"error": "Invalid or missing customer name."}
            self.orders[order_id]["customerName"] = name
            return 204, None
        del self.orders[order_id]
        return 204, None

    def _create_order(self, body, token):
        raw = body.get("bookId")
        book_id = int(raw) if isinstance(raw, int) or (isinstance(raw, str) and raw.isdigit()) else None
        book = next((b for b in self.books if b["id"] == book_id), None)
        if book is None:
            return 400, {"error": "Invalid or missing bookId."}
        name = body.get("customerName")
        if not isinstance(name, str) or len(name) < 2:
            return 400, {"error": "Invalid or missing customer name."}
        if not book["available"]:
            return 404, {"error": "This book is not in stock. Try again later."}
        order_id = "".join(secrets.choice(_ID_CHARS) for _ in range(21))
        self.orders[order_id] = {"id": order_id, "bookId": book_id, "customerName": name, "quantity": 1,
                                 "timestamp": int(time.time() * 1000), "_owner": token}
        return 201, {"created": True, "orderId": order_id}
