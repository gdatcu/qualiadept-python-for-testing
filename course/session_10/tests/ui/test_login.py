"""UI tests for logging in."""
import json
from pathlib import Path

import allure
import pytest

from pages.login_page import LoginPage

pytestmark = pytest.mark.ui
INVALID = json.loads((Path(__file__).parents[2] / "data" / "invalid_logins.json").read_text(encoding="utf-8"))


@allure.epic("OrangeHRM")
@allure.feature("Login")
class TestLogin:

    @pytest.mark.smoke
    @allure.title("A valid login opens the Dashboard")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_valid_login_opens_dashboard(self, app, settings):
        LoginPage().open().login_as(settings.username, settings.password)

    @allure.title("Invalid credentials: {case[id]}")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("case", INVALID, ids=[c["id"] for c in INVALID])
    def test_invalid_credentials_show_error(self, app, case):
        (LoginPage().open()
            .login_expecting_error(case["username"], case["password"])
            .should_show_error("Invalid credentials"))

    @allure.title("Empty form: both fields are required")
    def test_empty_form_shows_required(self, app):
        LoginPage().open().login_expecting_error("", "").should_show_required_errors(2)

    @allure.title("Logging out returns to the login page")
    def test_logout_returns_to_login(self, app, settings):
        dashboard = LoginPage().open().login_as(settings.username, settings.password)
        dashboard.top_bar.logout().should_be_opened()
