CSS, XPATH = "css selector", "xpath"   # the real values of selenium.webdriver.common.by.By
STATUS_FIELD = (XPATH, "//label[normalize-space()='Employment Status']/ancestor::div"
                       "[contains(concat(' ', normalize-space(@class), ' '), ' oxd-input-group ')]"
                       "//div[contains(concat(' ', normalize-space(@class), ' '), ' oxd-select-text-input ')]")
OPTIONS = (XPATH, "//div[@role='listbox']//div[@role='option']")


# --- The simulated driver (do not modify) ---
class FakeElement:
    def __init__(self, text="", on_click=None):
        self.text, self._on_click = text, on_click

    def click(self):
        if self._on_click:
            self._on_click(self)


class FakeOrangeSelectDriver:
    CHOICES = ["-- Select --", "Freelance", "Full-Time Contract", "Full-Time Permanent", "Full-Time Probation"]

    def __init__(self):
        self.is_open = False
        self.field = FakeElement("-- Select --", on_click=self._toggle)

    def _toggle(self, _):
        self.is_open = not self.is_open

    def _pick(self, option):
        self.field.text = option.text
        self.is_open = False

    def find_element(self, by, value):
        if (by, value) == STATUS_FIELD:
            return self.field
        raise LookupError(f"no such element: {value}")

    def find_elements(self, by, value):
        if (by, value) == OPTIONS and self.is_open:
            return [FakeElement(text, on_click=self._pick) for text in self.CHOICES]
        return []


class CustomSelect:
    PLACEHOLDER = "-- Select --"

    def __init__(self, driver, field_locator):
        self.driver, self.field_locator = driver, field_locator

    def _field(self):
        return self.driver.find_element(*self.field_locator)

    def _open(self):
        if not self.driver.find_elements(*OPTIONS):
            self._field().click()
        return self.driver.find_elements(*OPTIONS)

    def _close(self):
        if self.driver.find_elements(*OPTIONS):
            self._field().click()

    def selected_text(self):
        return self._field().text

    def options(self):
        texts = [o.text for o in self._open() if o.text != self.PLACEHOLDER]
        self._close()
        return texts

    def choose(self, text):
        opts = self._open()
        for option in opts:
            if option.text == text:
                option.click()
                return self.selected_text()
        available = [o.text for o in opts if o.text != self.PLACEHOLDER]
        self._close()
        raise ValueError(f"Option {text!r} does not exist. Available: {available}")
