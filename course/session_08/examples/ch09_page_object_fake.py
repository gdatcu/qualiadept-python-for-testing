"""Session 8 – the offline examples from Chapter 9 (run and verified). Run with: python examples/ch09_page_object_fake.py"""

# ---------- The offline lab from Chapter 4 (requires: pip install lxml) ----------
from lxml import html   # pip install lxml

# A simplified excerpt of the real OrangeHRM DOM: PIM > Employee List (December 2026)
PAGE = """<html><body>
<div class="oxd-table-filter">
  <h5 class="oxd-text oxd-text--h5 oxd-table-filter-title">Employee Information</h5>
  <form class="oxd-form">
    <div class="oxd-grid-item oxd-grid-item--gutters">
      <div class="oxd-input-group oxd-input-field-bottom-space" data-v-957b4417="">
        <div class="oxd-input-group__label-wrapper"><label class="oxd-label">Employee Id</label></div>
        <div><input class="oxd-input oxd-input--active" data-v-1f99f73c=""></div>
      </div>
    </div>
    <div class="oxd-grid-item oxd-grid-item--gutters">
      <div class="oxd-input-group oxd-input-field-bottom-space" data-v-957b4417="">
        <div class="oxd-input-group__label-wrapper"><label class="oxd-label">Employment Status</label></div>
        <div><div class="oxd-select-wrapper"><div class="oxd-select-text oxd-select-text--active">
          <div class="oxd-select-text-input" tabindex="0">-- Select --</div></div></div></div>
      </div>
    </div>
    <div class="oxd-form-actions">
      <button type="reset" class="oxd-button oxd-button--medium oxd-button--ghost"> Reset </button>
      <button type="submit" class="oxd-button oxd-button--medium oxd-button--secondary orangehrm-left-space"> Search </button>
    </div>
  </form>
</div>
<div class="oxd-table orangehrm-employee-list" role="table">
  <div class="oxd-table-header" role="rowgroup">
    <div class="oxd-table-row oxd-table-row--with-border" role="row">
      <div class="oxd-table-header-cell" role="columnheader">Id</div>
      <div class="oxd-table-header-cell" role="columnheader">First (&amp; Middle) Name</div>
      <div class="oxd-table-header-cell" role="columnheader">Last Name</div>
    </div>
  </div>
  <div class="oxd-table-body">
    <div class="oxd-table-card">
      <div class="oxd-table-row oxd-table-row--with-border oxd-table-row--clickable" role="row">
        <div class="oxd-table-cell" role="cell"><div>0420</div></div>
        <div class="oxd-table-cell" role="cell"><div>Lucas</div></div>
        <div class="oxd-table-cell" role="cell"><div>Andrade</div></div>
        <div class="oxd-table-cell" role="cell">
          <button class="oxd-icon-button"><i class="oxd-icon bi-trash"></i></button>
          <button class="oxd-icon-button"><i class="oxd-icon bi-pencil-fill"></i></button>
        </div>
      </div>
    </div>
    <div class="oxd-table-card">
      <div class="oxd-table-row oxd-table-row--with-border oxd-table-row--clickable" role="row">
        <div class="oxd-table-cell" role="cell"><div>0421</div></div>
        <div class="oxd-table-cell" role="cell"><div>John</div></div>
        <div class="oxd-table-cell" role="cell"><div>Tester2806</div></div>
        <div class="oxd-table-cell" role="cell">
          <button class="oxd-icon-button"><i class="oxd-icon bi-trash"></i></button>
          <button class="oxd-icon-button"><i class="oxd-icon bi-pencil-fill"></i></button>
        </div>
      </div>
    </div>
  </div>
</div>
</body></html>"""

doc = html.document_fromstring(PAGE)

def show(xpath):
    """Prints how many elements an XPath finds in the offline lab."""
    found = doc.xpath(xpath)
    print(f"{len(found)} element(s)  {xpath}")
    return found


class NoSuchElementException(Exception):
    """The same idea as selenium.common.exceptions.NoSuchElementException."""


def find_element(xpath):
    found = doc.xpath(xpath)
    if not found:
        raise NoSuchElementException(f"no such element: {xpath}")
    return found[0]            # as in Selenium: the FIRST element, even if there are several


def find_elements(xpath):
    return doc.xpath(xpath)    # a list, possibly empty, NEVER an exception

# -------------------- Example 1 --------------------
CSS, NAME = "css selector", "name"          # the real values of selenium.webdriver.common.by.By


class FakeElement:
    def __init__(self, text="", on_click=None):
        self.text, self.value, self._on_click = text, "", on_click

    def clear(self):
        self.value = ""

    def send_keys(self, text):
        self.value += text

    def click(self):
        if self._on_click:
            self._on_click()


class FakeOrangeHRM:
    """Imitates the login page: right credentials -> Dashboard; wrong -> alert; empty -> Required."""

    def __init__(self):
        self.user, self.pwd = FakeElement(), FakeElement()
        self.elements = {(NAME, "username"): self.user, (NAME, "password"): self.pwd,
                         (CSS, "button[type='submit']"): FakeElement("Login", self._submit)}
        self.messages = {}

    def _submit(self):
        self.messages = {}
        if not self.user.value or not self.pwd.value:
            self.messages[(CSS, "span.oxd-input-field-error-message")] = [
                FakeElement("Required") for f in (self.user, self.pwd) if not f.value]
        elif (self.user.value, self.pwd.value) == ("Admin", "admin123"):
            self.elements[(CSS, "h6.oxd-topbar-header-breadcrumb-module")] = FakeElement("Dashboard")
        else:
            self.elements[(CSS, ".oxd-alert-content-text")] = FakeElement("Invalid credentials")

    def find_element(self, by, value):
        if (by, value) in self.messages:
            return self.messages[(by, value)][0]
        if (by, value) not in self.elements:
            raise LookupError(f"no such element: {value}")
        return self.elements[(by, value)]

    def find_elements(self, by, value):
        return self.messages.get((by, value), [])


class LoginPageModel:
    USERNAME, PASSWORD = (NAME, "username"), (NAME, "password")
    SUBMIT = (CSS, "button[type='submit']")
    ERROR_ALERT = (CSS, ".oxd-alert-content-text")
    REQUIRED = (CSS, "span.oxd-input-field-error-message")
    HEADER = (CSS, "h6.oxd-topbar-header-breadcrumb-module")

    def __init__(self, driver):
        self.driver = driver

    def type(self, locator, text):
        field = self.driver.find_element(*locator)
        field.clear()
        field.send_keys(text)

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.driver.find_element(*self.SUBMIT).click()
        return self

    def text_of(self, locator):
        return self.driver.find_element(*locator).text


def check(name, condition):
    print(f"{name:<40} {'PASS' if condition else 'FAIL'}")


page = LoginPageModel(FakeOrangeHRM()).login("Admin", "admin123")
check("valid login -> Dashboard", page.text_of(page.HEADER) == "Dashboard")

page = LoginPageModel(FakeOrangeHRM()).login("Admin", "wrong_password")
check("wrong password -> Invalid credentials", page.text_of(page.ERROR_ALERT) == "Invalid credentials")

page = LoginPageModel(FakeOrangeHRM()).login("", "")
check("empty form -> 2 x Required",
      [e.text for e in page.driver.find_elements(*page.REQUIRED)] == ["Required", "Required"])
# → valid login -> Dashboard                 PASS
# → wrong password -> Invalid credentials    PASS
# → empty form -> 2 x Required               PASS
