"""Simulating situations that are hard to reproduce: 503 errors and timeouts (Session 7, Chapter 7)."""
from unittest import mock

import pytest
import requests

from src.api.client import SimpleBooksClient
from src.api.retry import call_with_retry

pytestmark = pytest.mark.api


def fake_response(status):
    response = requests.Response()
    response.status_code = status
    return response


def test_client_always_sends_a_timeout():
    session = mock.Mock(spec=requests.Session)
    SimpleBooksClient("https://simple-books-api.click", timeout=7, session=session).status()
    assert session.request.call_args.kwargs["timeout"] == 7


def test_timeout_reaches_the_test():
    session = mock.Mock(spec=requests.Session)
    session.request.side_effect = requests.Timeout("the server did not respond")
    client = SimpleBooksClient("https://simple-books-api.click", session=session)
    with pytest.raises(requests.Timeout):
        client.status()


def test_retry_recovers_after_temporary_errors():
    send = mock.Mock(side_effect=[fake_response(503), fake_response(503), fake_response(200)])
    pauses = []
    response = call_with_retry(send, attempts=3, delay=0.5, sleep=pauses.append)
    assert response.status_code == 200
    assert send.call_count == 3
    assert pauses == [0.5, 1.0]


def test_client_errors_are_not_retried():
    send = mock.Mock(return_value=fake_response(400))
    assert call_with_retry(send, attempts=3, sleep=lambda s: None).status_code == 400
    assert send.call_count == 1
