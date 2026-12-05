"""DashboardPage – the page we land on after a successful login."""
from src.pages.base_page import BasePage


class DashboardPage(BasePage):
    PATH = "/dashboard/index"
    TITLE = "h6.oxd-topbar-header-breadcrumb-module"

    @property
    def title(self) -> str:
        return self.text_of(self.TITLE)
