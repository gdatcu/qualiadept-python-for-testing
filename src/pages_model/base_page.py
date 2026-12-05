"""BasePage – the behaviour shared by every OrangeHRM page."""


class BasePage:
    BASE_URL = "https://opensource-demo.orangehrmlive.com/web/index.php"
    PATH = ""

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.BASE_URL + self.PATH)
        return self

    def type(self, selector: str, text: str) -> None:
        self.driver.type(selector, text)

    def click(self, selector: str) -> None:
        self.driver.click(selector)

    def text_of(self, selector: str) -> str:
        return self.driver.text_of(selector)

    @property
    def url(self) -> str:
        return self.driver.current_url

    def is_loaded(self) -> bool:
        return self.url.endswith(self.PATH)
