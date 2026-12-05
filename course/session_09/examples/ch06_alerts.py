"""Session 9 – the offline examples from Chapter 6 (run and verified). Run with: python examples/ch06_alerts.py"""

# -------------------- Example 1 --------------------
class NoAlertPresentException(Exception):
    """The same idea as selenium.common.exceptions.NoAlertPresentException."""


class FakeAlert:
    def __init__(self, page, kind, text):
        self.page, self.kind, self.text, self.typed = page, kind, text, None

    def send_keys(self, value):
        self.typed = value

    def accept(self):
        self.page.close_alert(self, ok=True)

    def dismiss(self):
        self.page.close_alert(self, ok=False)


class FakeAlertsPage:
    TEXTS = {"alert": "I am a JS Alert", "confirm": "I am a JS Confirm", "prompt": "I am a JS prompt"}

    def __init__(self):
        self.open_alert, self.result = None, ""

    def click(self, kind):
        self.open_alert = FakeAlert(self, kind, self.TEXTS[kind])

    @property
    def alert(self):                                   # like driver.switch_to.alert
        if self.open_alert is None:
            raise NoAlertPresentException("no such alert")
        return self.open_alert

    def close_alert(self, alert, ok):
        if alert.kind == "alert":
            self.result = "You successfully clicked an alert"
        elif alert.kind == "confirm":
            self.result = f"You clicked: {'Ok' if ok else 'Cancel'}"
        else:
            self.result = f"You entered: {alert.typed}" if ok else "You entered: null"
        self.open_alert = None


def handle_alert(page, accept=True, text=None):
    """Reads the alert, optionally types text, then accepts or dismisses it. Returns the alert text."""
    alert = page.alert
    message = alert.text
    if text is not None:
        alert.send_keys(text)
    if accept:
        alert.accept()
    else:
        alert.dismiss()
    return message


page = FakeAlertsPage()
for kind, accept, text in [("alert", True, None), ("confirm", False, None), ("prompt", True, "QualiAdept")]:
    page.click(kind)
    print(f"{handle_alert(page, accept, text):<18} -> {page.result}")
try:
    page.alert
except NoAlertPresentException as e:
    print("After closing:", e)
# → I am a JS Alert    -> You successfully clicked an alert
# → I am a JS Confirm  -> You clicked: Cancel
# → I am a JS prompt   -> You entered: QualiAdept
# → After closing: no such alert
