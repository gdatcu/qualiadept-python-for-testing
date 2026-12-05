"""Validating the structure of responses with JSON Schema (Session 7, Chapter 4)."""
import jsonschema
import pytest

pytestmark = pytest.mark.api


def test_every_book_in_the_list_matches_the_schema(api, schema):
    book_schema = schema("book_summary")
    for book in api.list_books().json():
        jsonschema.validate(book, book_schema)


MISSING_ISBN = pytest.mark.xfail(reason="BUG-API-7: the isbn field is missing")


@pytest.mark.parametrize("book_id", [1, *[pytest.param(i, marks=MISSING_ISBN) for i in (2, 3, 4, 5, 6)]])
def test_book_detail_matches_the_schema(api, schema, book_id):
    jsonschema.validate(api.get_book(book_id).json(), schema("book_detail"))


def test_order_matches_the_schema(auth_api, order_factory, schema):
    order_id = order_factory()
    jsonschema.validate(auth_api.get_order(order_id).json(), schema("order"))


def test_errors_have_a_consistent_shape(api, schema):
    for response in (api.get_book(999), api.list_books(limit=0), api.list_orders()):
        jsonschema.validate(response.json(), schema("error"))
