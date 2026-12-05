class FakeLoginDriver:
    """Simplified double: accepts only Admin / admin123."""

    def __init__(self):
        self.fields = {}
        self.clicks = []
        self.logged_in = False

    def type(self, selector: str, text: str) -> None:
        self.fields[selector] = text

    def click(self, selector: str) -> None:
        self.clicks.append(selector)
        if selector == "button[type='submit']":
            self.logged_in = (self.fields.get("input[name='username']") == "Admin"
                              and self.fields.get("input[name='password']") == "admin123")


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_input = "input[name='username']"
        self.password_input = "input[name='password']"
        self.submit_button = "button[type='submit']"
        self.is_logged_in = False
        self.attempts = 0

    def perform_login(self, username: str, password: str) -> bool:
        if not username or not password:
            raise ValueError("username and password are required")
        self.driver.type(self.username_input, username)
        self.driver.type(self.password_input, password)
        self.driver.click(self.submit_button)
        self.attempts += 1
        self.is_logged_in = self.driver.logged_in
        return self.is_logged_in
