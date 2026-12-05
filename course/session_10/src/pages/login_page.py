"""The OrangeHRM login page."""
from __future__ import annotations

import allure
from selene import browser, be, have

from pages.base_page import BasePage
from pages.dashboard_page import DashboardPage


class LoginPage(BasePage):
    URL = "/web/index.php/auth/login"

    def __init__(self):
        self.username = browser.element("[name=username]")
        self.password = browser.element("[name=password]")
        self.submit = browser.element("button[type=submit]")
        self.error = browser.element(".oxd-alert-content-text")
        self.field_errors = browser.all(".oxd-input-field-error-message")

    def should_be_opened(self):
        self.should_have_url("/auth/login")
        self.username.should(be.visible)
        return self

    @allure.step("Log in as {username}")
    def login_as(self, username: str, password: str) -> DashboardPage:
        self._submit_credentials(username, password)
        return DashboardPage().should_be_opened()

    @allure.step("Try to log in with: {username!r}")
    def login_expecting_error(self, username: str, password: str) -> LoginPage:
        self._submit_credentials(username, password)
        return self

    def _submit_credentials(self, username: str, password: str) -> None:
        self.username.should(be.visible).set_value(username)
        self.password.set_value(password)
        self.submit.click()

    @allure.step("Check the error message: {message}")
    def should_show_error(self, message: str = "Invalid credentials"):
        self.error.should(have.exact_text(message))
        return self

    def should_show_required_errors(self, count: int = 2):
        self.field_errors.should(have.exact_texts(*["Required"] * count))
        return self
