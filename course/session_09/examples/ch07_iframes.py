"""Session 9 – the offline examples from Chapter 7 (run and verified). Run with: python examples/ch07_iframes.py"""

# -------------------- Example 1 --------------------
from contextlib import contextmanager


class FakeFrameSwitch:
    def __init__(self, driver):
        self.driver = driver

    def frame(self, ref):
        self.driver.context.append(ref)

    def default_content(self):
        self.driver.context.clear()


class FakeFrameDriver:
    def __init__(self):
        self.context = []                     # an empty list = the main document
        self.switch_to = FakeFrameSwitch(self)

    def where(self):
        return " > ".join(["document"] + self.context)


@contextmanager
def inside_frame(driver, frame_ref):
    """Enters the iFrame and guarantees the return to the main document, even if the block fails."""
    driver.switch_to.frame(frame_ref)
    try:
        yield driver
    finally:
        driver.switch_to.default_content()


drv = FakeFrameDriver()
with inside_frame(drv, "mce_0_ifr"):
    print("Inside:", drv.where())
try:
    with inside_frame(drv, "frame-top"):
        drv.switch_to.frame("frame-middle")
        print("Inside:", drv.where())
        raise AssertionError("a check failed inside the iFrame")
except AssertionError:
    pass
print("After: ", drv.where())
# → Inside: document > mce_0_ifr
# → Inside: document > frame-top > frame-middle
# → After:  document
