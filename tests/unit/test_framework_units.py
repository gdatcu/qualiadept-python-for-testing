"""Unit tests for the framework parts that need no browser."""
import pytest

from config import Settings, as_bool
from pages.pim_page import parse_records

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("text, default, expected", [
    (None, True, True), ("", False, False), ("true", False, True), ("DA", False, True),
    ("0", True, False), ("no", True, False), ("  Yes ", False, True),
])
def test_as_bool(text, default, expected):
    assert as_bool(text, default) is expected


def test_settings_defaults_target_the_public_demo():
    s = Settings.from_env({})
    assert s.base_url == "https://opensource-demo.orangehrmlive.com"
    assert (s.username, s.password, s.headless) == ("Admin", "admin123", True)


def test_settings_read_and_clean_environment():
    s = Settings.from_env({"HRM_BASE_URL": "http://localhost:8080/", "HEADLESS": "false", "UI_TIMEOUT": "2.5"})
    assert s.base_url == "http://localhost:8080"      # no trailing '/'
    assert s.headless is False and s.timeout == 2.5


@pytest.mark.parametrize("label, expected", [
    ("(8) Records Found", 8), ("(1) Record Found", 1), ("No Records Found", 0), ("(120) Records Found", 120),
])
def test_parse_records(label, expected):
    assert parse_records(label) == expected


def test_parse_records_rejects_unknown_format():
    with pytest.raises(AssertionError):
        parse_records("Showing 1-8")
