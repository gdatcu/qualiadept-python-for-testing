"""Session 9 – the offline examples from Chapter 1 (run and verified). Run with: python examples/ch01_synchronisation.py"""

# -------------------- Example 1 --------------------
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


clock = FakeClock()
page = FakeVuePage(clock, render_ms=350)
try:
    page.find_element("css selector", "button[type='submit']")
except NoSuchElementException as e:
    print("Right after get():", e)
clock.sleep(0.5)
print("After 0.5 s:", page.find_element("css selector", "button[type='submit']"))
# → Right after get(): no such element: button[type='submit'] (t=0.00s)
# → After 0.5 s: <button button[type='submit']>
