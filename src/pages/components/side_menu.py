"""The side menu with the application modules."""
from __future__ import annotations

import allure
from selene import browser, be, have


class SideMenu:
    def __init__(self):
        self.items = browser.all(".oxd-main-menu-item")

    @allure.step("Go to the {module} module")
    def open_module(self, module: str):
        self.items.element_by(have.exact_text(module)).click()
        return self

    def should_have_modules(self, *modules: str):
        self.items.should(have.size_greater_than_or_equal(len(modules)))
        for module in modules:
            self.items.element_by(have.exact_text(module)).should(be.visible)
        return self
