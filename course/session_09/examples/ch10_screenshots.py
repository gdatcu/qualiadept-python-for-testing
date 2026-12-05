"""Session 9 – the offline examples from Chapter 10 (run and verified). Run with: python examples/ch10_screenshots.py"""

# -------------------- Example 1 --------------------
class Report:
    """A minimal report: in pytest, the real object has many more fields."""

    def __init__(self, failed):
        self.failed = failed


def should_capture(reports):
    """Capture only if the test itself (the `call` phase) failed."""
    return "call" in reports and reports["call"].failed


print(should_capture({"setup": Report(failed=False), "call": Report(failed=True)}))    # failed test
print(should_capture({"setup": Report(failed=False), "call": Report(failed=False)}))   # passed test
print(should_capture({"setup": Report(failed=True)}))                                  # the setup failed
# → True
# → False
# → False
