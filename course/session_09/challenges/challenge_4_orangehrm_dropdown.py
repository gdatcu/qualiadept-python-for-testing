# Starter code – Challenge 4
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


# --- Your code ---
class CustomSelect:
    PLACEHOLDER = "-- Select --"

    def __init__(self, driver, field_locator):
        self.driver, self.field_locator = driver, field_locator

    def selected_text(self):
        pass

    def options(self):
        pass

    def choose(self, text):
        pass

# Verification tests:
# # Verification tests – Challenge 4
# drv = FakeOrangeSelectDriver()
# status = CustomSelect(drv, STATUS_FIELD)
# assert status.selected_text() == "-- Select --"
# assert status.options() == ["Freelance", "Full-Time Contract", "Full-Time Permanent", "Full-Time Probation"]
# assert drv.is_open is False
# assert status.choose("Full-Time Permanent") == "Full-Time Permanent"
# assert drv.is_open is False
# try:
#     status.choose("Part-Time")
#     raise AssertionError("ValueError was expected")
# except ValueError as e:
#     assert "Freelance" in str(e)
# assert drv.is_open is False
# assert status.selected_text() == "Full-Time Permanent"
# print("Challenge 4: all tests passed")   # → Challenge 4: all tests passed
