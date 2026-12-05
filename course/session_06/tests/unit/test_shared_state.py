"""The shared-state trap: a class-scoped fixture, used WRONGLY (Session 6, Chapter 3)."""
import pytest


@pytest.fixture(scope="class")
def shared_cart():
    return []


class TestSharedCart:
    def test_add_one_book(self, shared_cart):
        shared_cart.append("book")
        assert shared_cart == ["book"]

    def test_second_test_sees_the_same_cart(self, shared_cart):
        # ⚠️ This test depends on the previous one: it passes only if they run in this order.
        assert shared_cart == ["book"]
