class FakeClock:
    def __init__(self):
        self.now = 0.0

    def sleep(self, seconds):
        self.now += seconds


import time


class _RealClock:
    @property
    def now(self):
        return time.monotonic()

    def sleep(self, seconds):
        time.sleep(seconds)


def poll_until(condition, timeout, interval=0.5, clock=None, ignored=()):
    clock = clock or _RealClock()
    start = clock.now
    while True:
        try:
            value = condition()
            if value:
                return value
        except ignored:
            pass
        if clock.now - start >= timeout:
            raise TimeoutError(f"condition not met within {timeout} s")
        clock.sleep(interval)
