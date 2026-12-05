"""Demo (Chapter 8): weak assertions that pass even when the API is broken."""
import pytest
import requests

from src.api.client import SimpleBooksClient
from src.api.fake_simple_books import FakeSimpleBooksAPI


class BrokenBooksAPI(FakeSimpleBooksAPI):
    """A "broken" API: it answers 200 OK, but sends an error in the body."""

    def _get_book(self, raw_id):
        return 200, {"error": "database timeout"}


@pytest.fixture
def broken_api(config):
    session = requests.Session()
    session.mount(config.api_base_url, BrokenBooksAPI())
    return SimpleBooksClient(config.api_base_url, session=session)


def test_weak_ai_generated(broken_api):
    response = broken_api.get_book(1)
    assert response.status_code in (200, 201, 404)
    assert response.json() is not None


def test_strong(broken_api):
    response = broken_api.get_book(1)
    assert response.status_code == 200
    book = response.json()
    assert book.get("id") == 1, f"unexpected response: {book}"
    assert book.get("name") == "The Russian"
