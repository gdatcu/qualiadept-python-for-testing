"""Controlled retry of a request, for temporary server errors (502, 503, 504)."""
import time

RETRY_ON = (502, 503, 504)


def call_with_retry(send, attempts=3, delay=0.5, retry_on=RETRY_ON, sleep=time.sleep):
    """Calls send() at most `attempts` times; waits delay, 2*delay, ... between attempts.
    Returns the last response. Client errors (4xx) are never retried: those are real defects."""
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    response = None
    for attempt in range(1, attempts + 1):
        response = send()
        if response.status_code not in retry_on:
            return response
        if attempt < attempts:
            sleep(delay * 2 ** (attempt - 1))
    return response
