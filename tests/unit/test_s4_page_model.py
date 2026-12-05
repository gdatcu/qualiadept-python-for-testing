"""Session 4 – the pure-Python Page Object model, tested with FakeDriver (no browser)."""
from pages_model.fake_driver import FakeDriver
from pages_model.login_page import LoginPage
from pages_model.dashboard_page import DashboardPage
from pages_model.pim_page import PimPage


def test_login_valid():
    dashboard = LoginPage(FakeDriver()).open().login("Admin", "admin123")
    assert isinstance(dashboard, DashboardPage)
    assert dashboard.title == "Dashboard"


def test_login_wrong_password():
    page = LoginPage(FakeDriver()).open().login("Admin", "wrong")
    assert page.error_message == "Invalid credentials"


def test_login_empty_fields():
    page = LoginPage(FakeDriver()).open().login("", "")
    assert page.required_message == "Required"


def test_password_not_in_log():
    driver = FakeDriver()
    LoginPage(driver).open().login("Admin", "admin123")
    assert all("admin123" not in action for action in driver.actions)


def test_navigation_login_dashboard_pim():
    driver = FakeDriver()
    LoginPage(driver).open().login("Admin", "admin123")
    pim = PimPage(driver)
    pim.menu.go_to("pim")
    assert pim.is_loaded()
    pim.menu.go_to("leave")
    assert driver.current_url.endswith("/leave/viewLeaveList")
