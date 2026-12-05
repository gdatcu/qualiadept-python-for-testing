"""Session 4 – the examples from Chapter 3 (run and verified)."""

# -------------------- Example 1 --------------------
class CartComponent:
    def __init__(self):
        # The selectors are internal details of the component (the _ prefix signals that)
        self._promo_input = "input[name='coupon']"
        self._apply_button = "#btn-apply-coupon"
        self._applied = []

    def apply_coupon(self, coupon_code: str) -> None:
        """The test asks "apply the coupon", without knowing the field's ID."""
        print(f"Typing coupon '{coupon_code}' into {self._promo_input} and pressing {self._apply_button}")
        self._applied.append(coupon_code.upper())

    @property
    def applied_coupons(self) -> tuple:
        return tuple(self._applied)       # an immutable copy: the test cannot change the internal list


cart = CartComponent()
cart.apply_coupon("qa20")   # → Typing coupon 'qa20' into input[name='coupon'] and pressing #btn-apply-coupon
print(cart.applied_coupons)   # → ('QA20',)

# -------------------- Example 2 --------------------
class TokenStore:
    def __init__(self, token: str):
        self.__token = token

    def masked(self) -> str:
        return self.__token[:4] + "…" + self.__token[-2:]


store = TokenStore("eyJhbGciOiJIUzI1NiJ9.abc")
print(store.masked())   # → eyJh…bc
try:
    print(store.__token)
except AttributeError as error:
    print(error)   # → 'TokenStore' object has no attribute '__token'
print(store._TokenStore__token[:6])   # → eyJhbG

# -------------------- Example 3 --------------------
class BasePage:
    """The parent class: the behaviour shared by every page of the application."""

    def __init__(self, driver, base_url: str = "https://opensource-demo.orangehrmlive.com/web/index.php"):
        self.driver = driver
        self.base_url = base_url

    def navigate_to(self, path: str) -> None:
        print(f"[Driver] Navigating to {self.base_url}{path}")

    def find_element(self, locator: str) -> str:
        print(f"[Driver] Locating element: {locator}")
        return f"Element({locator})"


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)          # the parent's constructor sets driver and base_url
        self.username_input = "input[name='username']"
        self.password_input = "input[name='password']"
        self.submit_button = "button[type='submit']"

    def open(self) -> None:
        self.navigate_to("/auth/login")

    def login(self, user: str, password: str) -> None:
        for locator in (self.username_input, self.password_input, self.submit_button):
            self.find_element(locator)
        print(f"[Login] Login triggered for {user}")


page = LoginPage(driver="simulated-driver")
page.open()   # → [Driver] Navigating to https://opensource-demo.orangehrmlive.com/web/index.php/auth/login
page.login("Admin", "admin123")
# → [Driver] Locating element: input[name='username']
# → [Driver] Locating element: input[name='password']
# → [Driver] Locating element: button[type='submit']
# → [Login] Login triggered for Admin
print(isinstance(page, BasePage))                  # → True
print([cls.__name__ for cls in LoginPage.mro()])   # → ['LoginPage', 'BasePage', 'object']

# -------------------- Example 4 --------------------
# (continued) – uses BasePage from the previous block
class AuditedPage(BasePage):
    def navigate_to(self, path: str) -> None:
        print(f"[Audit] {type(self).__name__} opens {path}")
        super().navigate_to(path)          # then the standard behaviour


AuditedPage(driver=None).navigate_to("/pim/viewEmployeeList")
# → [Audit] AuditedPage opens /pim/viewEmployeeList
# → [Driver] Navigating to https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList

# -------------------- Example 5 --------------------
# (continued) – uses BasePage from the previous blocks
class BrokenLoginPage(BasePage):
    def __init__(self, driver):
        # missing: super().__init__(driver)
        self.username_input = "input[name='username']"

    def open(self) -> None:
        print(self.driver)


try:
    BrokenLoginPage(driver="simulated-driver").open()
except AttributeError as error:
    print(error)   # → 'BrokenLoginPage' object has no attribute 'driver'

# -------------------- Example 6 --------------------
import json

class ConsoleReporter:
    def report(self, results: dict) -> str:
        passed = sum(1 for ok in results.values() if ok)
        return f"{passed}/{len(results)} tests passed"


class JsonReporter:
    def report(self, results: dict) -> str:
        failed = [name for name, ok in results.items() if not ok]
        return json.dumps({"total": len(results), "failed": failed})


def publish(reporter, results: dict) -> None:
    """Does not know which kind of reporter it gets: it only asks it to report."""
    print(reporter.report(results))


results = {"test_login_valid": True, "test_login_invalid": True, "test_logout": False}
for reporter in (ConsoleReporter(), JsonReporter()):
    publish(reporter, results)
# → 2/3 tests passed
# → {"total": 3, "failed": ["test_logout"]}

# -------------------- Example 7 --------------------
from abc import ABC, abstractmethod

class Page(ABC):
    @abstractmethod
    def is_loaded(self) -> bool:
        """Every page must know how to check whether it has loaded."""


class DashboardPage(Page):
    def is_loaded(self) -> bool:
        return True


class IncompletePage(Page):
    pass                                   # forgot to implement is_loaded()


print(DashboardPage().is_loaded())   # → True
try:
    IncompletePage()
except TypeError as error:
    print(error)   # → Can't instantiate abstract class IncompletePage without an implementation for abstract method 'is_loaded'
