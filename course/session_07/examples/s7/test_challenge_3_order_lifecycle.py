"""Challenge 3, pytest version: the same E2E flow, run through the framework's real client."""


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


class ClientAdapter:
    """The same send(...) interface as in the challenge, on top of SimpleBooksClient."""

    def __init__(self, client):
        self.client = client

    def send(self, method, path, token=None, json=None):
        response = self.client.request(method, path, json=json, headers={"Authorization": f"Bearer {token}"})
        return response.status_code, (response.json() if response.content else None)


def test_lifecycle_through_the_api(fake_api):
    token = fake_api.register_client("QualiAdept", "e2e.demo@example.com").json()["accessToken"]
    steps = order_lifecycle(ClientAdapter(fake_api), token, 1, "Ana Popescu")
    assert steps == [("create", 201), ("read", 200), ("delete", 204), ("read-after-delete", 404)]
    assert fake_api.request("GET", "/orders", headers={"Authorization": f"Bearer {token}"}).json() == []
