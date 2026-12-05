# src/pages/dashboard_page.py
from selenium.webdriver.common.by import By

from pages_selenium.web_base_page import WebBasePage


class DashboardPage(WebBasePage):
    PATH = "/web/index.php/dashboard/index"
    HEADER = (By.CSS_SELECTOR, "h6.oxd-topbar-header-breadcrumb-module")

    def header_text(self):
        return self.text_of(self.HEADER)
