"""Session 10 – the examples from Chapter 5."""

# -------------------- Example 1 --------------------
import allure
import pytest


@allure.epic("OrangeHRM")
@allure.feature("Login")
@allure.story("Locked user")
@allure.title("A locked account gets a clear message")
@allure.severity(allure.severity_level.CRITICAL)
@allure.link("https://lms.qualiadept.eu", name="Requirement in the LMS")
@allure.issue("HRM-142")
@pytest.mark.ui
def test_blocked_account_message(app):
    allure.dynamic.description("An example of Allure metadata; the test body is omitted.")
    ...  # the test steps, as in tests/ui/test_login.py

# -------------------- Example 2 --------------------
import allure


@allure.step("Log in as {username}")             # 1. a decorator on a method
def login(username, password):
    with allure.step("Fill in the form"):        # 2. a with block, for an ad-hoc step
        pass
    with allure.step("Click the Login button"):
        pass
    return "dashboard"


print(login("Admin", "admin123"))   # → dashboard

# -------------------- Example 3 --------------------
import json
import allure

payload = {"bookId": 1, "customerName": "QualiAdept"}
allure.attach(json.dumps(payload, indent=2), name="request-body",
              attachment_type=allure.attachment_type.JSON)
print("Attached")   # → Attached

# -------------------- Example 4 --------------------
def allure_environment(**values) -> str:
    """The content of the environment.properties file."""
    return "".join(f"{key}={value}\n" for key, value in values.items())


text = allure_environment(Browser="Chrome (headless)",
                          Base_URL="https://opensource-demo.orangehrmlive.com",
                          Python="3.12")
print(text, end="")
# → Browser=Chrome (headless)
# → Base_URL=https://opensource-demo.orangehrmlive.com
# → Python=3.12
