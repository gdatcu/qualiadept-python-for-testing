# src/pages/login_page.py
from selenium.webdriver.common.by import By

from pages_selenium.dashboard_page import DashboardPage
from pages_selenium.web_base_page import WebBasePage


class LoginPage(WebBasePage):
    PATH = "/web/index.php/auth/login"

    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_ALERT = (By.CSS_SELECTOR, ".oxd-alert-content-text")
    REQUIRED_MESSAGES = (By.CSS_SELECTOR, "span.oxd-input-field-error-message")

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)
        return DashboardPage(self.driver)

    def submit_empty(self):
        self.click(self.SUBMIT)
        return self

    def error_message(self):
        return self.text_of(self.ERROR_ALERT)

    def required_messages(self):
        self.find(self.REQUIRED_MESSAGES)              # waits for the first message
        return [e.text for e in self.find_all(self.REQUIRED_MESSAGES)]
