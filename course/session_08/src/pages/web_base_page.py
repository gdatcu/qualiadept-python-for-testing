# src/pages/web_base_page.py
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class WebBasePage:
    BASE_URL = "https://opensource-demo.orangehrmlive.com"
    PATH = "/"

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)   # the details in Session 9

    def open(self):
        self.driver.get(self.BASE_URL + self.PATH)
        return self

    def find(self, locator):
        """Waits until the element is visible, then returns it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        field = self.find(locator)
        field.send_keys(Keys.CONTROL, "a")
        field.send_keys(Keys.BACKSPACE)
        field.send_keys(text)

    def text_of(self, locator):
        return self.find(locator).text
