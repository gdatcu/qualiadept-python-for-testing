"""PimPage – the employee list; uses the MainMenu component through composition."""
from pages_model.base_page import BasePage
from pages_model.components.main_menu import MainMenu


class PimPage(BasePage):
    PATH = "/pim/viewEmployeeList"

    def __init__(self, driver):
        super().__init__(driver)
        self.menu = MainMenu(driver)
