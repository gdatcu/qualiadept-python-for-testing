"""Challenge 4, pytest version: the retry, verified with unittest.mock."""
from unittest import mock

import pytest
import requests

from src.api.retry import call_with_retry


def response(status):
    r = requests.Response()
    r.status_code = status
    return r


@pytest.mark.parametrize(
    "codes, expected_status, expected_calls, expected_pauses",
    [
        ([200], 200, 1, []),
        ([503, 200], 200, 2, [0.5]),
        ([503, 503, 200], 200, 3, [0.5, 1.0]),
        ([503, 503, 503], 503, 3, [0.5, 1.0]),
        ([404], 404, 1, []),
    ],
    ids=["ok-at-once", "one-retry", "two-retries", "gives-up-after-3", "4xx-no-retry"],
)
def test_retry(codes, expected_status, expected_calls, expected_pauses):
    send = mock.Mock(side_effect=[response(c) for c in codes])
    pauses = []
    assert call_with_retry(send, attempts=3, delay=0.5, sleep=pauses.append).status_code == expected_status
    assert send.call_count == expected_calls
    assert pauses == expected_pauses


def test_zero_attempts_is_a_configuration_error():
    with pytest.raises(ValueError):
        call_with_retry(mock.Mock(), attempts=0)
