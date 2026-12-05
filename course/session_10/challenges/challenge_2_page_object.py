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


# Starter code – Challenge 2
class DashboardPage:
    def __init__(self, browser):
        self.browser = browser

    def title(self):
        pass


class LoginPage:
    URL = "/web/index.php/auth/login"

    def __init__(self, browser):
        self.browser = browser

    def open(self):
        pass

    def login_as(self, username, password):
        pass

    def login_expecting_error(self, username, password):
        pass

# Verification tests:
# # Verification tests – Challenge 2
# b = FakeBrowser()
# dashboard = LoginPage(b).open().login_as("Admin", "admin123")
# assert isinstance(dashboard, DashboardPage)
# assert dashboard.title() == "Dashboard"
# assert b.log[0] == "open /web/index.php/auth/login"
#
# assert LoginPage(b).open().login_expecting_error("Admin", "wrong-password") == "Invalid credentials"
#
# failed_clearly = False
# try:
#     LoginPage(b).open().login_as("Admin", "wrong-password")
# except AssertionError as error:
#     failed_clearly = "dashboard" in str(error).lower()
# assert failed_clearly, "login_as must raise AssertionError when it does not reach the Dashboard"
#
# filled = {entry.split(" ", 1)[1] for entry in b.log if entry.startswith("fill")}
# assert filled == {"[name=username]", "[name=password]"}
# print("Challenge 2: all tests passed")   # → Challenge 2: all tests passed
