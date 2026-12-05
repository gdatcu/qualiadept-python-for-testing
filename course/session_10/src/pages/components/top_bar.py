"""The top bar: the module title and the user menu."""
from __future__ import annotations

import allure
from selene import browser, have


class TopBar:
    def __init__(self):
        self.header = browser.element("h6.oxd-topbar-header-breadcrumb-module")
        self.user_menu = browser.element(".oxd-userdropdown-tab")
        self.logout_link = browser.element("a[href$='/auth/logout']")

    @allure.step("Check the module title: {title}")
    def should_show_module(self, title: str):
        self.header.should(have.exact_text(title))
        return self

    @allure.step("Log out")
    def logout(self):
        from pages.login_page import LoginPage  # local import: avoids a circular import

        self.user_menu.click()
        self.logout_link.click()
        return LoginPage()
