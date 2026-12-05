# tests/ui/test_pim_filters.py
import pytest

from pages_selenium.login_page import LoginPage
from pages_selenium.pim_page import PimPage

pytestmark = pytest.mark.ui


@pytest.fixture
def pim(driver):
    LoginPage(driver).open().login("Admin", "admin123").header_text()
    page = PimPage(driver).open()
    assert page.is_loaded()
    return page


def test_employment_status_dropdown_shows_choice(pim):
    assert pim.choose_option("Employment Status", "Full-Time Permanent") == "Full-Time Permanent"


def test_filter_returns_only_matching_status(pim):
    pim.choose_option("Employment Status", "Full-Time Permanent")
    statuses = pim.search().column(PimPage.STATUS_COLUMN)
    assert all(status == "Full-Time Permanent" for status in statuses)
