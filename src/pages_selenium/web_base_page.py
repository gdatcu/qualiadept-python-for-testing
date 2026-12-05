# src/pages/web_base_page.py  (the Session 9 version)
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class WebBasePage:
    BASE_URL = "https://opensource-demo.orangehrmlive.com"
    PATH = "/"

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.BASE_URL + self.PATH)
        return self

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator), f"{locator} did not become visible")

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator), f"{locator} did not become clickable").click()

    def type(self, locator, text):
        field = self.find(locator)
        field.send_keys(Keys.CONTROL, "a")
        field.send_keys(Keys.BACKSPACE)
        field.send_keys(text)

    def text_of(self, locator):
        return self.find(locator).text

    def wait_gone(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator), f"{locator} did not disappear")

    def wait_url_contains(self, fragment):
        self.wait.until(EC.url_contains(fragment), f"the URL does not contain {fragment!r}")

    def scroll_into_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element
