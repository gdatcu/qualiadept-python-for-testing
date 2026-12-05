"""How often does a fixture run? A scope demonstration (Session 6, Chapter 3)."""
import pytest

CALLS = {"function": 0, "module": 0, "session": 0}


@pytest.fixture
def per_test():
    CALLS["function"] += 1
    return CALLS["function"]


@pytest.fixture(scope="module")
def per_module():
    CALLS["module"] += 1
    return CALLS["module"]


@pytest.fixture(scope="session")
def per_session():
    CALLS["session"] += 1
    return CALLS["session"]


def test_first(per_test, per_module, per_session):
    assert (per_test, per_module, per_session) == (1, 1, 1)


def test_second(per_test, per_module, per_session):
    assert (per_test, per_module, per_session) == (2, 1, 1)   # only the function fixture ran again


def test_third(per_test, per_module, per_session):
    assert (per_test, per_module, per_session) == (3, 1, 1)
