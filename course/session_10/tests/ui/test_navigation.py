"""UI tests for the side menu."""
import allure
import pytest

from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


@pytest.fixture
def dashboard(app, settings):
    """Every navigation test starts logged in, on the Dashboard."""
    return LoginPage().open().login_as(settings.username, settings.password)


@allure.feature("Navigation")
def test_side_menu_shows_main_modules(dashboard):
    dashboard.menu.should_have_modules("Admin", "PIM", "Leave", "Time", "Recruitment")


@allure.feature("Navigation")
@pytest.mark.parametrize("module", ["Admin", "PIM", "Leave", "Directory"])
def test_each_module_opens_with_its_title(dashboard, module):
    dashboard.menu.open_module(module)
    dashboard.top_bar.should_show_module(module)
