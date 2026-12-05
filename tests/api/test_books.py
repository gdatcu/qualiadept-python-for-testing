"""The public endpoints: /status and /books (Session 7, Chapters 2 and 4)."""
import pytest

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_status_is_ok(api):
    response = api.status()
    assert response.status_code == 200
    assert response.json() == {"status": "OK"}


def test_books_list_is_json(api):
    response = api.list_books()
    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")
    books = response.json()
    assert isinstance(books, list) and books, "the list of books must not be empty"


@pytest.mark.parametrize("book_type", ["fiction", "non-fiction"])
def test_filter_by_type(api, book_type):
    books = api.list_books(book_type=book_type).json()
    assert books, f"no book of type {book_type}"
    assert {b["type"] for b in books} == {book_type}


@pytest.mark.parametrize("limit, expected_count", [(1, 1), (2, 2), (20, 6)], ids=["limit-1", "limit-2", "limit-max-20"])
def test_valid_limit(api, limit, expected_count):
    response = api.list_books(limit=limit)
    assert response.status_code == 200
    assert len(response.json()) == expected_count


@pytest.mark.parametrize(
    "params, message",
    [
        ({"limit": 0}, "Must be greater than 0"),
        ({"limit": 21}, "Cannot be greater than 20"),
        ({"book_type": "poetry"}, "Must be one of: fiction, non-fiction"),
    ],
    ids=["limit-0", "limit-21", "unknown-type"],
)
def test_invalid_query_is_rejected(api, params, message):
    response = api.list_books(**params)
    assert response.status_code == 400
    assert message in response.json()["error"]


def test_book_detail(api):
    book = api.get_book(1).json()
    assert book["name"] == "The Russian"
    assert isinstance(book["price"], float) and book["price"] > 0


@pytest.mark.parametrize(
    "book_id, status, message",
    [(999, 404, "No book with id 999"), ("abc", 400, "The book id must be a number.")],
    ids=["missing", "non-numeric"],
)
def test_book_errors(api, book_id, status, message):
    response = api.get_book(book_id)
    assert response.status_code == status
    assert response.json() == {"error": message}


def test_response_time_is_acceptable(api):
    response = api.list_books()
    assert response.elapsed.total_seconds() < 2.0, f"slow response: {response.elapsed.total_seconds():.2f} s"
