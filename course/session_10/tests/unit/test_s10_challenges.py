"""Tests for the Session 10 challenges, run against the reference solutions. Run with: pytest -m unit -q"""
import importlib

import pytest

pytestmark = pytest.mark.unit

def test_challenge_1():
    globals().update(vars(importlib.import_module('solutions.solution_1_wait_until')))
    # Verification tests – Challenge 1
    class FakeClock:
        def __init__(self):
            self.now = 0.0

        def time(self):
            return self.now

        def sleep(self, seconds):
            self.now += seconds


    clock = FakeClock()
    attempts = wait_until(lambda: clock.time() >= 1.0, timeout=4, poll=0.25, clock=clock.time, sleep=clock.sleep)
    assert attempts == 5            # attempts at 0, 0.25, 0.5, 0.75 and 1.0 seconds
    assert clock.now == 1.0         # it did not wait a moment longer

    clock2 = FakeClock()
    try:
        wait_until(lambda: False, timeout=1, poll=0.25, clock=clock2.time, sleep=clock2.sleep)
        raise RuntimeError("TimeoutError was expected")
    except TimeoutError as error:
        assert "1" in str(error)
    assert clock2.now >= 1.0

    calls = []
    def appears_on_third_try():
        calls.append(1)
        if len(calls) < 3:
            raise LookupError("the element is not in the DOM yet")
        return True

    clock3 = FakeClock()
    assert wait_until(appears_on_third_try, timeout=2, poll=0.1, clock=clock3.time, sleep=clock3.sleep) == 3

def test_challenge_2():
    globals().update(vars(importlib.import_module('solutions.solution_2_page_object')))
    # Verification tests – Challenge 2
    b = FakeBrowser()
    dashboard = LoginPage(b).open().login_as("Admin", "admin123")
    assert isinstance(dashboard, DashboardPage)
    assert dashboard.title() == "Dashboard"
    assert b.log[0] == "open /web/index.php/auth/login"

    assert LoginPage(b).open().login_expecting_error("Admin", "wrong-password") == "Invalid credentials"

    failed_clearly = False
    try:
        LoginPage(b).open().login_as("Admin", "wrong-password")
    except AssertionError as error:
        failed_clearly = "dashboard" in str(error).lower()
    assert failed_clearly, "login_as must raise AssertionError when it does not reach the Dashboard"

    filled = {entry.split(" ", 1)[1] for entry in b.log if entry.startswith("fill")}
    assert filled == {"[name=username]", "[name=password]"}

def test_challenge_3():
    globals().update(vars(importlib.import_module('solutions.solution_3_allure_steps')))
    # Verification tests – Challenge 3
    REPORT.clear()

    @step("Open {path}")
    def open_page(path):
        return path

    @step("Log in as {user}")
    def login(user, password):
        open_page(path="/auth/login")
        return "dashboard"

    @step("Check the title {expected}")
    def check_title(expected, actual):
        assert actual == expected, f"{actual!r} != {expected!r}"

    assert login(user="Admin", password="admin123") == "dashboard"
    try:
        check_title(expected="Dashboard", actual="PIM")
    except AssertionError:
        pass
    else:
        raise RuntimeError("the exception should have been raised further")

    assert [s["title"] for s in REPORT] == ["Log in as Admin", "Check the title Dashboard"]
    assert REPORT[0]["status"] == "passed" and REPORT[1]["status"] == "failed"
    assert REPORT[0]["children"][0]["title"] == "Open /auth/login"
    assert REPORT[0]["children"][0]["children"] == []

def test_challenge_4():
    globals().update(vars(importlib.import_module('solutions.solution_4_workflow_audit')))
    # Verification tests – Challenge 4
    GOOD = {
        "permissions": {"contents": "read"},
        "jobs": {"ui": {"steps": [
            {"uses": "actions/checkout@v7"},
            {"uses": "actions/setup-python@v7", "with": {"python-version": "3.12"}},
            {"run": "pytest -m ui --alluredir=allure-results"},
            {"uses": "actions/upload-artifact@v7", "if": "always()", "with": {"path": "allure-results"}},
        ]}},
    }
    assert audit_workflow(GOOD) == []

    BAD = {"jobs": {
        "ui": {"steps": [
            {"uses": "actions/setup-python@v4"},
            {"run": "echo ${{ secrets.HRM_PASS }}"},
            {"uses": "actions/upload-artifact@v3", "with": {"path": "allure-results"}},
        ]},
        "lint": {"steps": [{"uses": "actions/checkout@v4.2.2"}, {"run": "ruff check ."}]},
    }}
    problems = audit_workflow(BAD)
    assert sorted({p.split()[0] for p in problems}) == ["R1", "R2", "R3", "R4", "R5"], problems
    assert any(p.startswith("R1") and "ui" in p for p in problems)
    assert sum(p.startswith("R2") for p in problems) == 3

    PINNED = {"permissions": {}, "jobs": {"x": {"steps": [
        {"uses": "actions/checkout@0123456789abcdef0123456789abcdef01234567"}]}}}
    assert audit_workflow(PINNED) == []

