# src/pages/pim_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages_selenium.web_base_page import WebBasePage


def has_class(name):
    """XPath predicate for a whole class (Session 8, Ch. 6.4)."""
    return f"contains(concat(' ', normalize-space(@class), ' '), ' {name} ')"


class PimPage(WebBasePage):
    PATH = "/web/index.php/pim/viewEmployeeList"
    HEADER = (By.CSS_SELECTOR, "h6.oxd-topbar-header-breadcrumb-module")
    SEARCH = (By.CSS_SELECTOR, "button[type='submit']")
    ROWS = (By.CSS_SELECTOR, ".oxd-table-card")
    CELLS = (By.CSS_SELECTOR, ".oxd-table-cell")
    LOADER = (By.CSS_SELECTOR, ".oxd-table-loader")
    LISTBOX = (By.CSS_SELECTOR, "div[role='listbox']")
    RECORDS = (By.CSS_SELECTOR, ".orangehrm-horizontal-padding span.oxd-text")
    STATUS_COLUMN = 5

    def _select_field(self, label):
        return (By.XPATH, f"//label[normalize-space()='{label}']/ancestor::div[{has_class('oxd-input-group')}]"
                          f"//div[{has_class('oxd-select-text-input')}]")

    def is_loaded(self):
        return self.text_of(self.HEADER) == "PIM"

    def choose_option(self, label, option):
        field = self._select_field(label)
        self.click(field)
        self.click((By.XPATH, f"//div[@role='listbox']//div[@role='option'][normalize-space()='{option}']"))
        self.wait_gone(self.LISTBOX)
        return self.text_of(field)

    def search(self):
        old_rows = self.find_all(self.ROWS)
        self.click(self.SEARCH)
        if old_rows:
            self.wait.until(EC.staleness_of(old_rows[0]), "the table did not reload after Search")
        self.wait_gone(self.LOADER)
        return self

    def records_text(self):
        return self.text_of(self.RECORDS)

    def column(self, index):
        return [row.find_elements(*self.CELLS)[index].text for row in self.find_all(self.ROWS)]
