"""Demo: the IDs pytest generates automatically when we do not pass ids=[...]."""
import pytest


@pytest.mark.parametrize(
    "username, password, expected_code",
    [
        ("Admin", "qaadmin#2026", "INVALID_CREDENTIALS"),
        ("", "QaAdmin#2026", "REQUIRED"),
        ("ana.popescu", "pässword", "INVALID_CREDENTIALS"),
    ],
)
def test_ids_without_names(username, password, expected_code):
    assert expected_code
