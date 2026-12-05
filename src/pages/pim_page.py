"""The employee list in the PIM module."""
from __future__ import annotations

import re

import allure
from selene import browser, be, have

from pages.base_page import BasePage
from pages.components.top_bar import TopBar

RECORDS = re.compile(r"\((\d+)\) Records? Found")
PAGE_SIZE = 50  # OrangeHRM shows at most 50 rows per page


def parse_records(label: str) -> int:
    """'(8) Records Found' -> 8, 'No Records Found' -> 0."""
    if "No Records" in label:
        return 0
    match = RECORDS.search(label)
    if match is None:
        raise AssertionError(f"Unexpected label format: {label!r}")
    return int(match.group(1))


class PimPage(BasePage):
    URL = "/web/index.php/pim/viewEmployeeList"

    def __init__(self):
        self.top_bar = TopBar()
        self.rows = browser.all(".oxd-table-card")
        self.records_label = browser.element("//span[contains(normalize-space(.), 'Record')]")

    def should_be_opened(self):
        self.should_have_url("/pim/")
        self.top_bar.should_show_module("PIM")
        return self

    def records_found(self) -> int:
        label = self.records_label.should(be.visible).locate().text
        return parse_records(label)

    @allure.step("Check the table has as many rows as the label says")
    def should_list_as_many_rows_as_records(self):
        expected = min(self.records_found(), PAGE_SIZE)
        self.rows.should(have.size(expected))
        return self
