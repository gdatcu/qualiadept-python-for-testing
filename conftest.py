"""Fixtures and hooks shared by the whole suite (Sessions 6–10)."""
from __future__ import annotations

import platform
import re
from datetime import datetime
from pathlib import Path

import allure
import pytest
from selene import browser
from selenium import webdriver

from config import Settings

PHASE_REPORT_KEY = pytest.StashKey[dict]()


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
    item.stash.setdefault(PHASE_REPORT_KEY, {})[report.when] = report   # Session 9: read by `driver`
    if report.when == "call" and report.failed and {"app", "driver"} & set(item.fixturenames):
        driver = browser.driver if "app" in item.fixturenames else item.funcargs["driver"]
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


# ---------------------------------------------------------------- merged from Sessions 6–9
def pytest_addoption(parser):
    """Session 6: --env chooses config/<env>.json; Session 7: --api-mode chooses the simulated or the real API."""
    parser.addoption(
        "--env", action="store", default=None,
        help="Test environment: dev, staging or prod (default: QA_ENV or staging)",
    )
    parser.addoption(
        "--api-mode", action="store", default="fake", choices=("fake", "live"),
        help="fake = the local simulated API, no network (default); live = the real Simple Books API",
    )


LEVELS = ("unit", "api", "ui")


def pytest_collection_modifyitems(config, items):
    """Every test gets the marker of its folder (tests/unit → unit, tests/api → api, tests/ui → ui),
    so `pytest -m unit` also selects the tests written in the early sessions, before markers."""
    for item in items:
        parts = item.path.parts
        if "tests" in parts:
            i = parts.index("tests") + 1
            if i < len(parts) and parts[i] in LEVELS:
                item.add_marker(getattr(pytest.mark, parts[i]))


EVIDENCE_DIR = Path("artifacts")


def _safe_name(nodeid):
    """Session 9: tests/ui/test_login.py::test_x[chrome] -> test_login__test_x_chrome"""
    path, _, test = nodeid.replace("\\", "/").partition("::")
    module = path.rsplit("/", 1)[-1].removesuffix(".py")
    base = f"{module}__{test.replace('::', '__')}" if test else module
    return re.sub(r"[^A-Za-z0-9_-]", "_", base).rstrip("_")[:80]


@pytest.fixture
def driver(request, settings: Settings):
    """Sessions 8–9: a plain Selenium WebDriver (explicit waits, Selenium Page Objects in src/pages_selenium).
    On failure it also keeps a screenshot + HTML in artifacts/ (Session 9), besides the Allure attachments."""
    options = webdriver.ChromeOptions()
    if settings.headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--lang=en-US")
    drv = webdriver.Chrome(options=options)
    yield drv
    report = request.node.stash.get(PHASE_REPORT_KEY, {})
    if "call" in report and report["call"].failed:
        EVIDENCE_DIR.mkdir(exist_ok=True)
        stem = EVIDENCE_DIR / f"{_safe_name(request.node.nodeid)}__{datetime.now():%Y%m%d-%H%M%S}"
        drv.save_screenshot(f"{stem}.png")
        Path(f"{stem}.html").write_text(drv.page_source, encoding="utf-8")
    drv.quit()
