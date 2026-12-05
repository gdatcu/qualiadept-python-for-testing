# Starter code – Challenge 3
REPORT = []   # the top-level steps; each step: {"title": ..., "status": ..., "children": [...]}

def step(title):
    """A decorator that records a step, like @allure.step."""
    pass

# Verification tests:
# # Verification tests – Challenge 3
# REPORT.clear()
#
# @step("Open {path}")
# def open_page(path):
#     return path
#
# @step("Log in as {user}")
# def login(user, password):
#     open_page(path="/auth/login")
#     return "dashboard"
#
# @step("Check the title {expected}")
# def check_title(expected, actual):
#     assert actual == expected, f"{actual!r} != {expected!r}"
#
# assert login(user="Admin", password="admin123") == "dashboard"
# try:
#     check_title(expected="Dashboard", actual="PIM")
# except AssertionError:
#     pass
# else:
#     raise RuntimeError("the exception should have been raised further")
#
# assert [s["title"] for s in REPORT] == ["Log in as Admin", "Check the title Dashboard"]
# assert REPORT[0]["status"] == "passed" and REPORT[1]["status"] == "failed"
# assert REPORT[0]["children"][0]["title"] == "Open /auth/login"
# assert REPORT[0]["children"][0]["children"] == []
# print("Challenge 3: all tests passed")   # → Challenge 3: all tests passed
