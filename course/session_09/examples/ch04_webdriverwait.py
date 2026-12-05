"""Session 9 – the offline examples from Chapter 4 (run and verified). Run with: python examples/ch04_webdriverwait.py"""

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

# ---------- Definitions reused from Chapter 3 ----------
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

# -------------------- Example 1 --------------------
class MiniWait:
    """A teaching version of WebDriverWait: the same idea, on a simulated clock."""

    def __init__(self, driver, timeout, clock, poll_frequency=0.5,
                 ignored_exceptions=(NoSuchElementException,)):
        self.driver, self.timeout, self.clock = driver, timeout, clock
        self.poll, self.ignored = poll_frequency, tuple(ignored_exceptions)
        self.calls = 0

    def until(self, method, message=""):
        end = self.clock.now + self.timeout
        while True:
            self.calls += 1
            try:
                value = method(self.driver)
                if value:
                    return value
            except self.ignored:
                pass
            if self.clock.now > end:
                raise TimeoutException(message or f"timeout after {self.timeout} s")
            self.clock.sleep(self.poll)


def presence_of_element_located(locator):
    """The same shape as EC.presence_of_element_located: a function that receives the driver."""
    def _predicate(driver):
        return driver.find_element(*locator)
    return _predicate


clock = FakeClock()
page = FakeVuePage(clock, render_ms=1200)
wait = MiniWait(page, timeout=10, clock=clock)
button = wait.until(presence_of_element_located(("css selector", "button[type='submit']")))
print(button, f"| found after {clock.now:.1f} s, in {wait.calls} attempts")
# → <button button[type='submit']> | found after 1.5 s, in 4 attempts

# -------------------- Example 2 --------------------
clock = FakeClock()
never = FakeVuePage(clock, render_ms=60_000)                  # the page never finishes loading
try:
    MiniWait(never, timeout=2, clock=clock).until(
        presence_of_element_located(("css selector", "#welcome")), "The dashboard did not load")
except TimeoutException as e:
    print(f"TimeoutException: {e} (after {clock.now:.1f} s)")
# → TimeoutException: The dashboard did not load (after 2.5 s)

# -------------------- Example 3 --------------------
class rows_at_least:
    """Custom condition: at least `n` rows in the table. Returns the list, so you can use it directly."""

    def __init__(self, locator, n):
        self.locator, self.n = locator, n

    def __call__(self, driver):
        rows = driver.find_elements(*self.locator)
        return rows if len(rows) >= self.n else False


class FakeTableDriver:
    """The table fills up gradually: a new row every 0.5 s, at most 5."""

    def __init__(self, clock):
        self.clock = clock

    def find_elements(self, by, value):
        return ["row"] * min(5, int(self.clock.now / 0.5))


clock = FakeClock()
rows = MiniWait(FakeTableDriver(clock), timeout=10, clock=clock).until(
    rows_at_least(("css selector", ".oxd-table-card"), 3))
print(len(rows), "rows after", clock.now, "s")
# → 3 rows after 1.5 s
