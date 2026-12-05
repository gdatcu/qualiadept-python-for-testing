"""The Dashboard page, the first page after logging in."""
from __future__ import annotations

from pages.base_page import BasePage
from pages.components.side_menu import SideMenu
from pages.components.top_bar import TopBar
from pages.pim_page import PimPage


class DashboardPage(BasePage):
    URL = "/web/index.php/dashboard/index"

    def __init__(self):
        self.top_bar = TopBar()
        self.menu = SideMenu()

    def should_be_opened(self):
        self.should_have_url("/dashboard")
        self.top_bar.should_show_module("Dashboard")
        return self

    def go_to_pim(self) -> PimPage:
        self.menu.open_module("PIM")
        return PimPage().should_be_opened()
