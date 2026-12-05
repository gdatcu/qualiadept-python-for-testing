# tests/ui/test_login.py
import pytest

from pages_selenium.login_page import LoginPage


@pytest.mark.ui
def test_valid_login_opens_dashboard(driver):
    dashboard = LoginPage(driver).open().login("Admin", "admin123")
    assert dashboard.header_text() == "Dashboard"
    assert "/dashboard/index" in driver.current_url


@pytest.mark.ui
def test_wrong_password_shows_error(driver):
    page = LoginPage(driver).open()
    page.login("Admin", "wrong_password")
    assert page.error_message() == "Invalid credentials"


@pytest.mark.ui
def test_empty_form_shows_required_messages(driver):
    page = LoginPage(driver).open().submit_empty()
    assert page.required_messages() == ["Required", "Required"]
