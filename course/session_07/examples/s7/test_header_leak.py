"""Demo (Chapter 6): a token put in the shared session also ends up in the "public" requests."""
from src.api.client import SimpleBooksClient


def test_naive_shared_session_leaks_the_token(fake_api):
    token = fake_api.register_client("QualiAdept", "leak.demo@example.com").json()["accessToken"]
    fake_api.session.headers["Authorization"] = f"Bearer {token}"     # the "convenient" shortcut
    response = fake_api.status()                                      # a public request
    leaked = "Authorization" in response.request.headers
    assert not leaked, "the public request sent the token!"


def test_token_per_client_does_not_leak(fake_api):
    token = fake_api.register_client("QualiAdept", "safe.demo@example.com").json()["accessToken"]
    private = SimpleBooksClient(fake_api.base_url, token=token, session=fake_api.session)
    assert private.list_orders().status_code == 200                   # the private client has access
    response = fake_api.status()                                      # the public client, same session
    leaked = "Authorization" in response.request.headers
    assert not leaked
