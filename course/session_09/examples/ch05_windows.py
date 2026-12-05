"""Session 9 – the offline examples from Chapter 5 (run and verified). Run with: python examples/ch05_windows.py"""

# -------------------- Example 1 --------------------
class FakeSwitchTo:
    def __init__(self, browser):
        self.browser = browser

    def window(self, handle):
        if handle not in self.browser.windows:
            raise LookupError(f"no such window: {handle}")
        self.browser.current_window_handle = handle


class FakeBrowser:
    def __init__(self):
        self.windows = {"A": "The Internet"}
        self.current_window_handle = "A"
        self.switch_to = FakeSwitchTo(self)

    @property
    def window_handles(self):
        return list(self.windows)

    @property
    def title(self):
        return self.windows[self.current_window_handle]

    def click_open_link(self):                        # imitates the “Click Here” link (target=_blank)
        self.windows["B"] = "New Window"


def switch_to_new_window(driver, known_handles):
    """Moves into the only window that appeared after `known_handles`. Otherwise, a clear error."""
    new = set(driver.window_handles) - set(known_handles)
    if len(new) != 1:
        raise RuntimeError(f"expected exactly one new window, found {len(new)}")
    handle = new.pop()
    driver.switch_to.window(handle)
    return handle


browser = FakeBrowser()
before = browser.window_handles
browser.click_open_link()
print(switch_to_new_window(browser, before), "->", browser.title)
try:
    switch_to_new_window(browser, browser.window_handles)   # no new window
except RuntimeError as e:
    print("Error:", e)
# → B -> New Window
# → Error: expected exactly one new window, found 0
