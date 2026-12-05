# Starter code – Challenge 3
class OrdersApi:
    """An in-memory orders API, with the same status codes as the Simple Books API."""

    def __init__(self, stock):
        self.stock = dict(stock)          # book_id -> True / False (in stock)
        self.orders = {}
        self.next_id = 1

    def send(self, method, path, token=None, json=None):
        if token != "valid-token":
            return 401, {"error": "Invalid bearer token."}
        if method == "POST" and path == "/orders":
            if not self.stock.get(json.get("bookId")):
                return 404, {"error": "This book is not in stock. Try again later."}
            order_id = f"ord-{self.next_id}"
            self.next_id += 1
            self.orders[order_id] = {"id": order_id, **json, "quantity": 1}
            return 201, {"created": True, "orderId": order_id}
        order_id = path.rsplit("/", 1)[-1]
        if order_id not in self.orders:
            return 404, {"error": f"No order with id {order_id}."}
        if method == "GET":
            return 200, dict(self.orders[order_id])
        if method == "DELETE":
            del self.orders[order_id]
            return 204, None
        return 404, {"error": "The resource could not be found."}


def order_lifecycle(api, token, book_id, customer_name):
    """Creates, reads and deletes an order and checks it is gone. Returns the list of steps."""
    pass


# Solution to Challenge 3
def order_lifecycle(api, token, book_id, customer_name):
    steps = []
    status, body = api.send("POST", "/orders", token, {"bookId": book_id, "customerName": customer_name})
    steps.append(("create", status))
    assert status == 201, f"create: {status} {body}"
    order_id = body["orderId"]
    deleted = False
    try:
        status, order = api.send("GET", f"/orders/{order_id}", token)
        steps.append(("read", status))
        assert status == 200, f"read: {status}"
        assert (order["bookId"], order["customerName"]) == (book_id, customer_name), f"wrong data: {order}"
        status, _ = api.send("DELETE", f"/orders/{order_id}", token)
        steps.append(("delete", status))
        assert status == 204, f"delete: {status}"
        deleted = True
        status, _ = api.send("GET", f"/orders/{order_id}", token)
        steps.append(("read-after-delete", status))
        assert status == 404, f"the order still exists: {status}"
    finally:
        if not deleted:
            api.send("DELETE", f"/orders/{order_id}", token)
    return steps


# Verification tests – Challenge 3
api = OrdersApi({1: True, 2: False})
steps = order_lifecycle(api, "valid-token", 1, "Ana Popescu")
assert steps == [("create", 201), ("read", 200), ("delete", 204), ("read-after-delete", 404)], steps
assert api.orders == {}
for token, book_id in [("valid-token", 2), ("other-token", 1)]:          # out of stock / wrong token
    try:
        order_lifecycle(api, token, book_id, "Ana Popescu")
        raise RuntimeError("AssertionError expected")
    except AssertionError:
        pass


class ForgetfulApi(OrdersApi):
    """An API with a defect: it "forgets" the customer name on reading."""

    def send(self, method, path, token=None, json=None):
        status, body = super().send(method, path, token, json)
        if method == "GET" and status == 200:
            body["customerName"] = "???"
        return status, body


broken = ForgetfulApi({1: True})
try:
    order_lifecycle(broken, "valid-token", 1, "Ana Popescu")
    raise RuntimeError("AssertionError expected")
except AssertionError:
    pass
assert broken.orders == {}, "the order must be deleted even if the check failed"
print("Challenge 3: all tests passed")   # → Challenge 3: all tests passed
