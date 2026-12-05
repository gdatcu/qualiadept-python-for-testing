# Starter code – Challenge 1
class FakeClock:
    def __init__(self):
        self.now = 0.0

    def sleep(self, seconds):
        self.now += seconds


def poll_until(condition, timeout, interval=0.5, clock=None, ignored=()):
    """Calls condition() until it returns a truthy value or the time runs out."""
    pass

# Verification tests:
# # Verification tests – Challenge 1
# clock = FakeClock()
# calls = []
#
#
# def ready_after_1_2s():
#     calls.append(clock.now)
#     return "OK" if clock.now >= 1.2 else None
#
#
# assert poll_until(ready_after_1_2s, timeout=5, interval=0.5, clock=clock) == "OK"
# assert calls == [0.0, 0.5, 1.0, 1.5]
#
# clock = FakeClock()
# try:
#     poll_until(lambda: False, timeout=2, interval=0.5, clock=clock)
#     raise AssertionError("TimeoutError was expected")
# except TimeoutError as e:
#     assert "2 s" in str(e)
# assert clock.now == 2.0
#
# clock = FakeClock()
# attempts = iter([LookupError("not yet"), LookupError("not yet"), "done"])
#
#
# def flaky():
#     value = next(attempts)
#     if isinstance(value, Exception):
#         raise value
#     return value
#
#
# assert poll_until(flaky, timeout=5, clock=clock, ignored=(LookupError,)) == "done"
# try:
#     poll_until(lambda: 1 / 0, timeout=5, clock=FakeClock())
#     raise AssertionError("ZeroDivisionError should have propagated")
# except ZeroDivisionError:
#     pass
# print("Challenge 1: all tests passed")   # → Challenge 1: all tests passed
