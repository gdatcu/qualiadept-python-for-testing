import re

MIN_MAJOR = {"actions/checkout": 5, "actions/setup-python": 6,
             "actions/upload-artifact": 5, "actions/download-artifact": 5}
FULL_SHA = re.compile(r"^[0-9a-f]{40}$")
SECRET_ECHO = re.compile(r"echo\s+.*\$\{\{\s*secrets\.", re.IGNORECASE)


def audit_workflow(wf: dict) -> list:
    problems = []
    if "permissions" not in wf:
        problems.append("R4 workflow: the permissions block is missing (least privilege)")
    for job_name, job in wf.get("jobs", {}).items():
        steps = job.get("steps", [])
        if not any(s.get("uses", "").startswith("actions/checkout@") for s in steps):
            problems.append(f"R1 {job_name}: actions/checkout is missing")
        for s in steps:
            action, _, ref = s.get("uses", "").partition("@")
            if action in MIN_MAJOR and not FULL_SHA.match(ref):
                match = re.match(r"v?(\d+)", ref)
                if match is None or int(match.group(1)) < MIN_MAJOR[action]:
                    problems.append(f"R2 {job_name}: {action}@{ref} is too old (minimum v{MIN_MAJOR[action]})")
            path = str(s.get("with", {}).get("path", ""))
            if action == "actions/upload-artifact" and "results" in path and "always()" not in str(s.get("if", "")):
                problems.append(f"R3 {job_name}: results are kept only if the tests pass (if: always() is missing)")
            if SECRET_ECHO.search(s.get("run", "")):
                problems.append(f"R5 {job_name}: a step prints a secret to the log")
    return problems
