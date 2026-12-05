"""Challenge 2, pytest version: manual validation of a book, applied to the API response."""
import pytest

REQUIRED = {"id": int, "name": str, "type": str, "available": bool, "author": str,
            "isbn": str, "price": (int, float), "current-stock": int}
INTERNAL = ("PK", "SK", "GSI1PK", "GSI1SK", "entityType")


def validate_book(book):
    problems = []
    for key, expected in REQUIRED.items():
        if key not in book:
            problems.append(f"missing field {key}")
        elif isinstance(book[key], bool) and expected is not bool or not isinstance(book[key], expected):
            problems.append(f"wrong type for {key}")
    if isinstance(book.get("price"), (int, float)) and not isinstance(book.get("price"), bool) and book["price"] <= 0:
        problems.append("invalid price")
    if "type" in book and book["type"] not in ("fiction", "non-fiction"):
        problems.append("unknown book type")
    problems += [f"internal field exposed: {key}" for key in INTERNAL if key in book]
    return problems


def test_book_1_only_exposes_internal_fields(fake_api):
    problems = validate_book(fake_api.get_book(1).json())
    assert set(problems) == {f"internal field exposed: {k}" for k in INTERNAL}


@pytest.mark.parametrize("book_id", [2, 3, 4, 5, 6])
def test_other_books_miss_the_isbn(fake_api, book_id):
    assert "missing field isbn" in validate_book(fake_api.get_book(book_id).json())
