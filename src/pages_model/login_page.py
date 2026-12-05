"""LoginPage – the OrangeHRM login page."""
from pages_model.base_page import BasePage
from pages_model.dashboard_page import DashboardPage


class LoginPage(BasePage):
    PATH = "/auth/login"
    USERNAME = "input[name='username']"
    PASSWORD = "input[name='password']"
    SUBMIT = "button[type='submit']"
    ERROR = ".oxd-alert-content-text"
    REQUIRED = ".oxd-input-field-error-message"

    def login(self, username: str, password: str):
        """The user intention: log me in. Returns the page we land on."""
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)
        dashboard = DashboardPage(self.driver)
        return dashboard if dashboard.is_loaded() else self

    @property
    def error_message(self) -> str:
        return self.text_of(self.ERROR)

    @property
    def required_message(self) -> str:
        return self.text_of(self.REQUIRED)
