"""Bonus Chapter: the Azure incident of 29 February 2012, turned into parametrized tests."""
from datetime import date

import pytest


def cert_valid_to(created: date) -> date:
    """The expiry date of a certificate valid for one year, correct in leap years too."""
    try:
        return created.replace(year=created.year + 1)
    except ValueError:                       # 29 February does not exist in the following year
        return created.replace(year=created.year + 1, day=28)


@pytest.mark.parametrize(
    "created, expected",
    [
        (date(2026, 3, 15), date(2027, 3, 15)),
        (date(2028, 2, 28), date(2029, 2, 28)),
        (date(2028, 2, 29), date(2029, 2, 28)),
        (date(2027, 12, 31), date(2028, 12, 31)),
    ],
    ids=["ordinary-day", "28-february", "29-february-leap-year", "end-of-year"],
)
def test_certificate_valid_for_one_year(created, expected):
    assert cert_valid_to(created) == expected
