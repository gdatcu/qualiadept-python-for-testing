# Starter code – Challenge 1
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
        # 1. Store the driver and define the selectors: username_input, password_input, submit_button
        # 2. Initialise the state: is_logged_in = False, attempts = 0
        pass

    def perform_login(self, username: str, password: str) -> bool:
        # 3. If username or password is empty, raise ValueError (without touching the driver)
        # 4. Fill in the fields, press the button, increase attempts
        # 5. Update is_logged_in from driver.logged_in and return the value
        pass

# Verification tests (uncomment them once you complete the code):
# # Verification tests – Challenge 1
# driver = FakeLoginDriver()
# page = LoginPage(driver)
# assert page.is_logged_in is False and page.attempts == 0
# assert page.perform_login("Admin", "wrong") is False
# assert page.perform_login("Admin", "admin123") is True
# assert page.is_logged_in is True and page.attempts == 2
# assert driver.clicks == ["button[type='submit']", "button[type='submit']"]
# try:
#     page.perform_login("", "admin123")
#     raise AssertionError("ValueError was expected")
# except ValueError:
#     pass
# assert page.attempts == 2                      # the invalid attempt did not reach the driver
# assert LoginPage(FakeLoginDriver()).is_logged_in is False   # the state does not leak between objects
# print("Challenge 1: all tests passed")   # → Challenge 1: all tests passed
