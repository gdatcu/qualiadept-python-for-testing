"""The fixture for the examples/s7 demos: a fresh simulated API for each test, always offline."""
import pytest
import requests

from src.api.client import SimpleBooksClient
from src.api.fake_simple_books import FakeSimpleBooksAPI


@pytest.fixture
def fake_api(config):
    session = requests.Session()
    session.mount(config.api_base_url, FakeSimpleBooksAPI())
    yield SimpleBooksClient(config.api_base_url, session=session)
    session.close()
