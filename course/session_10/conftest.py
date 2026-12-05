"""Fixtures and hooks shared by the whole suite."""
from __future__ import annotations

import platform
from pathlib import Path

import allure
import pytest
from selene import browser
from selenium import webdriver

from config import Settings


@pytest.fixture(scope="session")
def settings() -> Settings:
    return Settings.from_env()


@pytest.fixture
def app(settings: Settings):
    """Sets up the Selene browser for one UI test and closes it at the end."""
    options = webdriver.ChromeOptions()
    if settings.headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser.config.driver_options = options
    browser.config.base_url = settings.base_url
    browser.config.timeout = settings.timeout
    browser.config.window_width = settings.window_width
    browser.config.window_height = settings.window_height
    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """When a UI test fails, attach the screenshot and the page HTML to Allure."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and "app" in item.fixturenames:
        driver = browser.driver
        allure.attach(driver.get_screenshot_as_png(), name="screenshot",
                      attachment_type=allure.attachment_type.PNG)
        allure.attach(driver.page_source, name="page-source",
                      attachment_type=allure.attachment_type.HTML)
        allure.attach(driver.current_url, name="url",
                      attachment_type=allure.attachment_type.TEXT)


def allure_environment(**values) -> str:
    """The content of environment.properties, shown on the report's first page."""
    return "".join(f"{key}={value}\n" for key, value in values.items())


def pytest_sessionfinish(session):
    """At the end of the run, write the test environment into the Allure folder (if requested)."""
    results_dir = session.config.getoption("--alluredir", default=None)
    if not results_dir:
        return
    path = Path(results_dir)
    path.mkdir(parents=True, exist_ok=True)
    s = Settings.from_env()
    (path / "environment.properties").write_text(allure_environment(
        Base_URL=s.base_url,
        Browser="Chrome (headless)" if s.headless else "Chrome",
        Python=platform.python_version(),
    ), encoding="utf-8")
