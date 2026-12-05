"""UI tests for the employee list (PIM)."""
import allure
import pytest

from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


@allure.feature("PIM")
@allure.title("The 'Records Found' label matches the table rows")
def test_records_label_matches_table_rows(app, settings):
    pim = LoginPage().open().login_as(settings.username, settings.password).go_to_pim()
    pim.should_list_as_many_rows_as_records()
