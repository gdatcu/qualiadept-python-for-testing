# Starter code – Challenge 4
import time


def call_with_retry(send, attempts=3, delay=0.5, retry_on=(502, 503, 504), sleep=time.sleep):
    """Retries send() for temporary errors; returns the last response."""
    pass


# Verification tests – Challenge 4
class Resp:
    def __init__(self, status_code):
        self.status_code = status_code


def scripted(*codes):
    calls = []
    answers = iter(codes)

    def send():
        calls.append(1)
        return Resp(next(answers))
    return send, calls


send, calls = scripted(503, 503, 200)
pauses = []
assert call_with_retry(send, attempts=3, delay=0.5, sleep=pauses.append).status_code == 200
assert len(calls) == 3 and pauses == [0.5, 1.0], (calls, pauses)
send, calls = scripted(503, 503, 503)
pauses = []
assert call_with_retry(send, attempts=3, delay=1, sleep=pauses.append).status_code == 503
assert len(calls) == 3 and pauses == [1, 2], "no pause after the last attempt"
send, calls = scripted(404)
assert call_with_retry(send, sleep=pauses.append).status_code == 404 and len(calls) == 1, "4xx is not retried"
send, calls = scripted(200)
pauses = []
call_with_retry(send, sleep=pauses.append)
assert pauses == []
try:
    call_with_retry(scripted(200)[0], attempts=0)
    raise RuntimeError("ValueError expected")
except ValueError:
    pass
print("Challenge 4: all tests passed")   # → Challenge 4: all tests passed
