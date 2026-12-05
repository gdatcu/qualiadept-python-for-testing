"""The base class for every OrangeHRM page."""
from __future__ import annotations

import allure
from selene import browser, have


class BasePage:
    URL = "/"

    def open(self):
        with allure.step(f"Open page {self.URL}"):
            browser.open(self.URL)
        return self

    def should_have_url(self, fragment: str):
        browser.should(have.url_containing(fragment))
        return self
