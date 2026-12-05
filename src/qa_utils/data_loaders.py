"""Session 3 – loading and validating test data: JSON payloads, run metrics, JSON and CSV files."""
import json
from pathlib import Path
import csv

class InvalidPayloadError(ValueError):
    """The received payload does not respect the expected contract."""

REQUIRED_USER_FIELDS = ("user_id", "email", "role")

def parse_and_validate_user(raw_payload: str) -> dict:
    try:
        data = json.loads(raw_payload)
    except json.JSONDecodeError as err:
        raise InvalidPayloadError(f"Invalid JSON: {err.msg} (line {err.lineno})") from err
    if not isinstance(data, dict):
        raise InvalidPayloadError("The payload must be a JSON object")
    missing = sorted(f for f in REQUIRED_USER_FIELDS if f not in data)
    if missing:
        raise InvalidPayloadError("Missing fields: " + ", ".join(missing))
    user_id = data["user_id"]
    if not isinstance(user_id, int) or isinstance(user_id, bool):
        raise InvalidPayloadError("user_id must be an integer")
    return {"user_id": user_id, "email": str(data["email"]).strip().lower(), "role": data["role"]}


def build_execution_metrics(*test_results: dict) -> dict:
    passed = failed = 0
    for result in test_results:
        status = result.get("status")
        if status == "passed":
            passed += 1
        elif status == "failed":
            failed += 1
        else:
            raise ValueError(f"Unknown status {status!r} for test {result.get('name')!r}")
    total = len(test_results)
    average = round(sum(r["duration_ms"] for r in test_results) / total, 1) if total else 0.0
    return {"total_tests": total, "passed_tests": passed, "failed_tests": failed, "average_duration_ms": average}


class InvalidTestDataError(Exception):
    """The test data file is missing or does not respect the expected format."""

def load_test_data(path, required_fields: tuple) -> list:
    path = Path(path)
    if not path.exists():
        raise InvalidTestDataError(f"{path.name}: the file does not exist")
    try:
        records = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        raise InvalidTestDataError(f"{path.name}: invalid JSON at line {err.lineno}") from err
    if not isinstance(records, list):
        raise InvalidTestDataError(f"{path.name}: a list of records was expected")
    problems = []
    for index, record in enumerate(records, start=1):
        missing = sorted(f for f in required_fields if f not in record)
        if missing:
            problems.append(f"#{index}: " + ", ".join(missing))
    if problems:
        raise InvalidTestDataError(f"{path.name}: missing fields -> " + "; ".join(problems))
    return records


REQUIRED_COLUMNS = ("username", "password", "expected_status")

def load_csv_cases(path) -> tuple:
    cases, errors = [], []
    with open(Path(path), newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = sorted(set(REQUIRED_COLUMNS) - set(reader.fieldnames or []))
        if missing:
            raise ValueError("Incomplete header, missing: " + ", ".join(missing))
        for row in reader:
            raw = row["expected_status"]
            try:
                status = int(raw)
            except (TypeError, ValueError):
                errors.append(f"line {reader.line_num}: expected_status {raw!r} is not a number")
                continue
            cases.append({**row, "expected_status": status})
    return cases, errors
