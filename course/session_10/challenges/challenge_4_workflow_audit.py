# Starter code – Challenge 4
MIN_MAJOR = {"actions/checkout": 5, "actions/setup-python": 6,
             "actions/upload-artifact": 5, "actions/download-artifact": 5}

def audit_workflow(wf: dict) -> list:
    """Return the list of problems found, each starting with R1..R5."""
    pass

# Verification tests:
# # Verification tests – Challenge 4
# GOOD = {
#     "permissions": {"contents": "read"},
#     "jobs": {"ui": {"steps": [
#         {"uses": "actions/checkout@v7"},
#         {"uses": "actions/setup-python@v7", "with": {"python-version": "3.12"}},
#         {"run": "pytest -m ui --alluredir=allure-results"},
#         {"uses": "actions/upload-artifact@v7", "if": "always()", "with": {"path": "allure-results"}},
#     ]}},
# }
# assert audit_workflow(GOOD) == []
#
# BAD = {"jobs": {
#     "ui": {"steps": [
#         {"uses": "actions/setup-python@v4"},
#         {"run": "echo ${{ secrets.HRM_PASS }}"},
#         {"uses": "actions/upload-artifact@v3", "with": {"path": "allure-results"}},
#     ]},
#     "lint": {"steps": [{"uses": "actions/checkout@v4.2.2"}, {"run": "ruff check ."}]},
# }}
# problems = audit_workflow(BAD)
# assert sorted({p.split()[0] for p in problems}) == ["R1", "R2", "R3", "R4", "R5"], problems
# assert any(p.startswith("R1") and "ui" in p for p in problems)
# assert sum(p.startswith("R2") for p in problems) == 3
#
# PINNED = {"permissions": {}, "jobs": {"x": {"steps": [
#     {"uses": "actions/checkout@0123456789abcdef0123456789abcdef01234567"}]}}}
# assert audit_workflow(PINNED) == []
# print("Challenge 4: all tests passed")   # → Challenge 4: all tests passed
