import time


def wait_until(condition, timeout=4.0, poll=0.1, clock=None, sleep=None):
    clock = clock or time.monotonic
    sleep = sleep or time.sleep
    deadline = clock() + timeout
    attempts, last_error = 0, None
    while True:
        attempts += 1
        try:
            if condition():
                return attempts
            last_error = None
        except Exception as error:          # the element is still missing: try again
            last_error = error
        if clock() >= deadline:
            reason = f"; last error: {last_error!r}" if last_error else ""
            raise TimeoutError(f"The condition was not met within {timeout} s ({attempts} attempts){reason}")
        sleep(poll)
