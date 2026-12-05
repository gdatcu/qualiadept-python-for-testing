"""Challenge 3, pytest version: validating the scenario file."""
import json

import pytest

ALLOWED_RESULTS = {"OK", "REQUIRED", "INVALID_CREDENTIALS", "INACTIVE", "LOCKED"}
REQUIRED_KEYS = ("id", "username", "password", "expected")


def load_cases(json_text):
    data = json.loads(json_text)
    cases, seen = [], set()
    for i, item in enumerate(data, start=1):
        missing = [k for k in REQUIRED_KEYS if k not in item]
        if missing:
            raise ValueError(f"case {i}: missing key {missing[0]!r}")
        case_id = item["id"]
        if case_id in seen:
            raise ValueError(f"case {i}: ID {case_id!r} is repeated")
        if not case_id.isascii() or " " in case_id:
            raise ValueError(f"case {i}: ID {case_id!r} must be ASCII, without spaces")
        if item["expected"] not in ALLOWED_RESULTS:
            raise ValueError(f"case {i}: unknown result {item['expected']!r}")
        seen.add(case_id)
        cases.append((case_id, item["username"], item["password"], item["expected"]))
    return cases


def test_valid_file_keeps_the_order():
    text = json.dumps([
        {"id": "admin-valid", "username": "Admin", "password": "QaAdmin#2026", "expected": "OK"},
        {"id": "empty-password", "username": "Admin", "password": "", "expected": "REQUIRED"},
    ])
    assert [c[0] for c in load_cases(text)] == ["admin-valid", "empty-password"]


@pytest.mark.parametrize(
    "text, message",
    [
        pytest.param('[{"id": "x", "username": "Admin", "expected": "OK"}]', "missing key", id="missing-key"),
        pytest.param('[{"id": "x", "username": "a", "password": "b", "expected": "OK"},'
                     ' {"id": "x", "username": "c", "password": "d", "expected": "OK"}]', "is repeated", id="duplicate-id"),
        pytest.param('[{"id": "pässword-empty", "username": "a", "password": "", "expected": "REQUIRED"}]', "ASCII", id="id-with-diacritics"),
        pytest.param('[{"id": "x", "username": "a", "password": "b", "expected": "SUCCES"}]', "unknown result", id="unknown-result"),
    ],
)
def test_invalid_file_is_rejected(text, message):
    with pytest.raises(ValueError, match=message):
        load_cases(text)
