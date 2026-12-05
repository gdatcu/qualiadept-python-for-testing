# Starter code – Challenge 1
def wait_until(condition, timeout=4.0, poll=0.1, clock=None, sleep=None):
    """Repeat condition() until it returns True or the time runs out.
    Returns the number of attempts; on timeout raises TimeoutError."""
    pass

# Verification tests:
# # Verification tests – Challenge 1
# class FakeClock:
#     def __init__(self):
#         self.now = 0.0
#
#     def time(self):
#         return self.now
#
#     def sleep(self, seconds):
#         self.now += seconds
#
#
# clock = FakeClock()
# attempts = wait_until(lambda: clock.time() >= 1.0, timeout=4, poll=0.25, clock=clock.time, sleep=clock.sleep)
# assert attempts == 5            # attempts at 0, 0.25, 0.5, 0.75 and 1.0 seconds
# assert clock.now == 1.0         # it did not wait a moment longer
#
# clock2 = FakeClock()
# try:
#     wait_until(lambda: False, timeout=1, poll=0.25, clock=clock2.time, sleep=clock2.sleep)
#     raise RuntimeError("TimeoutError was expected")
# except TimeoutError as error:
#     assert "1" in str(error)
# assert clock2.now >= 1.0
#
# calls = []
# def appears_on_third_try():
#     calls.append(1)
#     if len(calls) < 3:
#         raise LookupError("the element is not in the DOM yet")
#     return True
#
# clock3 = FakeClock()
# assert wait_until(appears_on_third_try, timeout=2, poll=0.1, clock=clock3.time, sleep=clock3.sleep) == 3
# print("Challenge 1: all tests passed")   # → Challenge 1: all tests passed
