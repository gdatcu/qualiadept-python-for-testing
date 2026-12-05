"""Session 9 – the offline examples from Chapter 3 (run and verified). Run with: python examples/ch03_implicit_wait.py"""

# ---------- Definitions reused from Chapter 1 ----------
class FakeClock:
    """A simulated clock: time passes only when someone “sleeps”. The examples run instantly."""

    def __init__(self):
        self.now = 0.0

    def sleep(self, seconds):
        self.now += seconds


class NoSuchElementException(Exception):
    """The same idea as selenium.common.exceptions.NoSuchElementException."""


class FakeVuePage:
    """Imitates a Vue page: the element we look for appears only after `render_ms` milliseconds."""

    def __init__(self, clock, render_ms):
        self.clock, self.render_ms = clock, render_ms

    def find_element(self, by, value):
        if self.clock.now * 1000 < self.render_ms:
            raise NoSuchElementException(f"no such element: {value} (t={self.clock.now:.2f}s)")
        return f"<button {value}>"

# -------------------- Example 1 --------------------
class ImplicitWaitDriver:
    """Imitates find_elements with implicitly_wait: if it finds nothing, it keeps trying until the timeout."""

    def __init__(self, clock, implicit, appears_at=None):
        self.clock, self.implicit, self.appears_at = clock, implicit, appears_at

    def find_elements(self, by, value):
        deadline = self.clock.now + self.implicit
        while True:
            if self.appears_at is not None and self.clock.now >= self.appears_at:
                return ["<div class='oxd-alert'>"]
            if self.clock.now >= deadline:
                return []
            self.clock.sleep(0.25)


clock = FakeClock()
driver_sim = ImplicitWaitDriver(clock, implicit=10)        # the alert never appears: successful login
start = clock.now
assert driver_sim.find_elements("css selector", ".oxd-alert") == []
print(f"The absence check took {clock.now - start:.1f} s")
# → The absence check took 10.0 s

# -------------------- Example 2 --------------------
class TimeoutException(Exception):
    """The same idea as selenium.common.exceptions.TimeoutException."""


def explicit_wait(clock, condition, timeout, poll=0.5):
    """A simplified loop, with the same logic as WebDriverWait.until()."""
    end = clock.now + timeout
    while True:
        try:
            value = condition()
            if value:
                return value
        except NoSuchElementException:
            pass
        if clock.now > end:
            raise TimeoutException(f"timeout after {clock.now:.1f} s")
        clock.sleep(poll)


class SlowFindDriver:
    """find_element with implicitly_wait: it searches as long as the implicit wait allows, then gives up."""

    def __init__(self, clock, implicit):
        self.clock, self.implicit = clock, implicit

    def find_element(self, by, value):
        self.clock.sleep(self.implicit)
        raise NoSuchElementException(value)


clock = FakeClock()
slow = SlowFindDriver(clock, implicit=10)
try:
    explicit_wait(clock, lambda: slow.find_element("css selector", "#missing"), timeout=15)
except TimeoutException as e:
    print("We expected 15 s ->", e)
# → We expected 15 s -> timeout after 20.5 s
