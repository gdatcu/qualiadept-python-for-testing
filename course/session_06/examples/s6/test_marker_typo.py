"""Demo: a typo in a marker, caught by --strict-markers."""
import pytest


@pytest.mark.smok          # should be: smoke
def test_login_page_opens():
    assert True
