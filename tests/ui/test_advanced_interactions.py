# tests/ui/test_advanced_interactions.py
import os

import pytest

from pages_selenium.internet_pages import (AlertsPage, CheckboxesPage, DropdownPage, DynamicLoadingPage,
                                  IframePage, WindowsPage)

pytestmark = pytest.mark.ui


def test_dynamic_loading_shows_hello_world(driver):
    assert DynamicLoadingPage(driver).open().start_and_read() == "Hello World!"


def test_js_alert_is_accepted(driver):
    page = AlertsPage(driver).open()
    assert page.accept_alert() == "I am a JS Alert"
    assert page.result() == "You successfully clicked an alert"


@pytest.mark.parametrize("accept, expected", [(True, "You clicked: Ok"), (False, "You clicked: Cancel")])
def test_js_confirm(driver, accept, expected):
    page = AlertsPage(driver).open()
    assert page.answer_confirm(accept) == "I am a JS Confirm"
    assert page.result() == expected


def test_js_prompt_echoes_text(driver):
    page = AlertsPage(driver).open()
    page.answer_prompt("QualiAdept")
    assert page.result() == "You entered: QualiAdept"


def test_new_window_and_back(driver):
    page = WindowsPage(driver).open()
    original, _ = page.open_new_window()
    assert page.heading() == "New Window"
    driver.close()
    driver.switch_to.window(original)
    assert page.heading() == "Opening a new window"


def test_text_inside_iframe(driver):
    assert IframePage(driver).open().editor_text() == "Your content goes here."


def test_native_dropdown(driver):
    page = DropdownPage(driver).open()
    page.choose("Option 2")
    assert page.selected() == "Option 2"


def test_checkboxes_are_set_idempotently(driver):
    page = CheckboxesPage(driver).open()
    assert page.states() == [False, True]
    for _ in range(2):                                   # the second pass must not change anything
        page.set_state(0, True)
        page.set_state(1, True)
    assert page.states() == [True, True]


@pytest.mark.skipif(os.getenv("DEMO_FAIL") != "1", reason="demo: set DEMO_FAIL=1 to see the screenshot")
def test_demo_failure_creates_screenshot(driver):
    AlertsPage(driver).open()
    assert driver.title == "A deliberately wrong title"
