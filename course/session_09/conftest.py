# conftest.py  (the Session 9 version)
import os
import re
from datetime import datetime
from pathlib import Path

import pytest
from pytest import CollectReport, StashKey
from selenium import webdriver

ARTIFACTS = Path("artifacts")
phase_report_key = StashKey[dict[str, CollectReport]]()


@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    rep = yield                                        # let the other hooks build the report
    item.stash.setdefault(phase_report_key, {})[rep.when] = rep
    return rep


def _safe_name(nodeid):
    """tests/ui/test_login.py::test_x[chrome] -> test_login__test_x_chrome"""
    path, _, test = nodeid.replace("\\", "/").partition("::")
    module = path.rsplit("/", 1)[-1].removesuffix(".py")
    base = f"{module}__{test.replace('::', '__')}" if test else module
    return re.sub(r"[^A-Za-z0-9_-]", "_", base).rstrip("_")[:80]


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS", "1") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--lang=en-US")
    drv = webdriver.Chrome(options=options)
    yield drv

    report = request.node.stash.get(phase_report_key, {})
    if "call" in report and report["call"].failed:
        ARTIFACTS.mkdir(exist_ok=True)
        stem = ARTIFACTS / f"{_safe_name(request.node.nodeid)}__{datetime.now():%Y%m%d-%H%M%S}"
        drv.save_screenshot(f"{stem}.png")
        Path(f"{stem}.html").write_text(drv.page_source, encoding="utf-8")
        print(f"\n[QualiAdept] Evidence saved: {stem}.png / .html")
    drv.quit()
