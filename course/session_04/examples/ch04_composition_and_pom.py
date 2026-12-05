"""Session 4 – the examples from Chapter 4 (run and verified)."""

# -------------------- Example 1 --------------------
class NavigationHeader:
    def click_logo(self) -> None:
        print("Navigating to Home")

    def search(self, query: str) -> None:
        print(f"Searching for: {query}")


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.header = NavigationHeader()          # composition: the page HAS a header
        self.order_summary = "#order-summary"


checkout = CheckoutPage("simulated-driver")
checkout.header.search("iPhone 15")   # → Searching for: iPhone 15

# -------------------- Example 2 --------------------
class FakeDriver:
    """Test double (fake + spy) for the browser: simulates the OrangeHRM login, without a browser."""

    BASE = "https://opensource-demo.orangehrmlive.com/web/index.php"
    USERS = {"Admin": "admin123"}

    def __init__(self):
        self.current_url = ""
        self._fields = {}
        self._texts = {}
        self.actions = []                       # the "spy": everything that happened, in order

    def get(self, url: str) -> None:
        self.current_url = url
        self._fields.clear()
        self._texts.clear()
        self.actions.append("GET " + url.replace(self.BASE, ""))

    def type(self, selector: str, text: str) -> None:
        self._fields[selector] = text
        shown = "***" if "password" in selector else text      # never write passwords to the log!
        self.actions.append(f"TYPE {selector} <- {shown!r}")

    def click(self, selector: str) -> None:
        self.actions.append(f"CLICK {selector}")
        if selector == "button[type='submit']" and self.current_url.endswith("/auth/login"):
            user = self._fields.get("input[name='username']", "")
            password = self._fields.get("input[name='password']", "")
            if not user or not password:
                self._texts[".oxd-input-field-error-message"] = "Required"
            elif self.USERS.get(user) == password:
                self.get(self.BASE + "/dashboard/index")
                self._texts["h6.oxd-topbar-header-breadcrumb-module"] = "Dashboard"
            else:
                self._texts[".oxd-alert-content-text"] = "Invalid credentials"

    def text_of(self, selector: str) -> str:
        return self._texts.get(selector, "")


driver = FakeDriver()
driver.get(FakeDriver.BASE + "/auth/login")
driver.type("input[name='username']", "Admin")
driver.type("input[name='password']", "admin123")
driver.click("button[type='submit']")
print(driver.current_url.endswith("/dashboard/index"))   # → True
for action in driver.actions:
    print(action)
# → GET /auth/login
# → TYPE input[name='username'] <- 'Admin'
# → TYPE input[name='password'] <- '***'
# → CLICK button[type='submit']
# → GET /dashboard/index

# -------------------- Example 3 --------------------
# (continued) – uses the FakeDriver class from the previous block
class BasePage:
    """The behaviour shared by every OrangeHRM page."""

    BASE_URL = "https://opensource-demo.orangehrmlive.com/web/index.php"
    PATH = ""

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.BASE_URL + self.PATH)
        return self

    def type(self, selector: str, text: str) -> None:
        self.driver.type(selector, text)

    def click(self, selector: str) -> None:
        self.driver.click(selector)

    def text_of(self, selector: str) -> str:
        return self.driver.text_of(selector)

    @property
    def url(self) -> str:
        return self.driver.current_url

    def is_loaded(self) -> bool:
        return self.url.endswith(self.PATH)


class DashboardPage(BasePage):
    PATH = "/dashboard/index"
    TITLE = "h6.oxd-topbar-header-breadcrumb-module"

    @property
    def title(self) -> str:
        return self.text_of(self.TITLE)


class LoginPage(BasePage):
    PATH = "/auth/login"
    USERNAME = "input[name='username']"
    PASSWORD = "input[name='password']"
    SUBMIT = "button[type='submit']"
    ERROR = ".oxd-alert-content-text"

    def login(self, username: str, password: str):
        """The user's intention: "log me in". Returns the page we land on."""
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)
        dashboard = DashboardPage(self.driver)
        return dashboard if dashboard.is_loaded() else self

    @property
    def error_message(self) -> str:
        return self.text_of(self.ERROR)


driver = FakeDriver()
dashboard = LoginPage(driver).open().login("Admin", "admin123")
print(type(dashboard).__name__, "|", dashboard.title)   # → DashboardPage | Dashboard

login_page = LoginPage(FakeDriver()).open()
result = login_page.login("Admin", "wrong-password")
print(result is login_page, "|", result.error_message)   # → True | Invalid credentials

# -------------------- Example 4 --------------------
# (continued) – uses FakeDriver, LoginPage and DashboardPage from above
def test_login_valid():
    dashboard = LoginPage(FakeDriver()).open().login("Admin", "admin123")
    assert isinstance(dashboard, DashboardPage)
    assert dashboard.title == "Dashboard"

def test_login_wrong_password():
    page = LoginPage(FakeDriver()).open().login("Admin", "wrong")
    assert page.error_message == "Invalid credentials"

def test_password_not_in_log():
    driver = FakeDriver()
    LoginPage(driver).open().login("Admin", "admin123")
    assert all("admin123" not in action for action in driver.actions)


for test in (test_login_valid, test_login_wrong_password, test_password_not_in_log):
    test()
    print("PASSED", test.__name__)
# → PASSED test_login_valid
# → PASSED test_login_wrong_password
# → PASSED test_password_not_in_log

# -------------------- Example 5 --------------------
# (continued)
class MainMenu:
    """Component: the left-hand menu, present on every page after login."""
    def __init__(self, driver):
        self.driver = driver

    @staticmethod
    def item(module: str) -> str:
        return f"a.oxd-main-menu-item[href*='{module}']"

    def go_to(self, module: str) -> None:
        self.driver.click(self.item(module))


class PimPage(BasePage):
    PATH = "/pim/viewEmployeeList"

    def __init__(self, driver):
        super().__init__(driver)
        self.menu = MainMenu(driver)           # composition


driver = FakeDriver()
pim = PimPage(driver).open()
pim.menu.go_to("leave")
print(driver.actions[-1])   # → CLICK a.oxd-main-menu-item[href*='leave']
print(pim.is_loaded())      # → True
