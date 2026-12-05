# Test data for Challenge 2 – a simplified "browser", no Selenium
class FakeBrowser:
    VALID = ("Admin", "admin123")

    def __init__(self):
        self.url, self.fields, self.alert, self.log = None, {}, None, []

    def open(self, path):
        self.url, self.fields, self.alert = path, {}, None
        self.log.append(f"open {path}")

    def fill(self, selector, text):
        self.fields[selector] = text
        self.log.append(f"fill {selector}")

    def click(self, selector):
        self.log.append(f"click {selector}")
        if selector == "button[type=submit]" and self.url.endswith("/auth/login"):
            creds = (self.fields.get("[name=username]", ""), self.fields.get("[name=password]", ""))
            if creds == self.VALID:
                self.url = "/web/index.php/dashboard/index"
            else:
                self.alert = "Invalid credentials"

    def text_of(self, selector):
        if selector == ".oxd-alert-content-text":
            return self.alert
        if selector == "h6.oxd-topbar-header-breadcrumb-module" and "/dashboard" in self.url:
            return "Dashboard"
        return None


class DashboardPage:
    HEADER = "h6.oxd-topbar-header-breadcrumb-module"

    def __init__(self, browser):
        self.browser = browser

    def title(self):
        return self.browser.text_of(self.HEADER)


class LoginPage:
    URL = "/web/index.php/auth/login"
    USERNAME, PASSWORD = "[name=username]", "[name=password]"
    SUBMIT, ERROR = "button[type=submit]", ".oxd-alert-content-text"

    def __init__(self, browser):
        self.browser = browser

    def open(self):
        self.browser.open(self.URL)
        return self

    def _submit(self, username, password):
        self.browser.fill(self.USERNAME, username)
        self.browser.fill(self.PASSWORD, password)
        self.browser.click(self.SUBMIT)

    def login_as(self, username, password):
        self._submit(username, password)
        if "/dashboard" not in (self.browser.url or ""):
            raise AssertionError(f"Did not reach the Dashboard after logging in as {username!r}; URL: {self.browser.url}")
        return DashboardPage(self.browser)

    def login_expecting_error(self, username, password):
        self._submit(username, password)
        error = self.browser.text_of(self.ERROR)
        if error is None:
            raise AssertionError("An error message was expected, but none appeared")
        return error
