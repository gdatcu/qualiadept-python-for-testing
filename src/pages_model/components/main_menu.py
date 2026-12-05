"""MainMenu – component: the left-hand menu, present on every page after login."""


class MainMenu:
    def __init__(self, driver):
        self.driver = driver

    @staticmethod
    def item(module: str) -> str:
        return f"a.oxd-main-menu-item[href*='{module}']"

    def go_to(self, module: str) -> None:
        self.driver.click(self.item(module))
