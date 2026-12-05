# Starter code – Challenge 2
REQUIRED = {"id": int, "name": str, "type": str, "available": bool, "author": str,
            "isbn": str, "price": (int, float), "current-stock": int}
INTERNAL = ("PK", "SK", "GSI1PK", "GSI1SK", "entityType")


def validate_book(book):
    """Returns the list of problems found in the `book` dictionary (empty list = valid book)."""
    pass


# Solution to Challenge 2
def validate_book(book):
    problems = []
    for key, expected in REQUIRED.items():
        if key not in book:
            problems.append(f"missing field {key}")
            continue
        value = book[key]
        if (isinstance(value, bool) and expected is not bool) or not isinstance(value, expected):
            problems.append(f"wrong type for {key}")
    price = book.get("price")
    if isinstance(price, (int, float)) and not isinstance(price, bool) and price <= 0:
        problems.append("invalid price")
    if isinstance(book.get("type"), str) and book["type"] not in ("fiction", "non-fiction"):
        problems.append("unknown book type")
    problems += [f"internal field exposed: {key}" for key in INTERNAL if key in book]
    return problems


# Verification tests – Challenge 2
book_1 = {"id": 1, "entityType": "BOOK", "available": True, "timestamp": 1752239490804,
          "created": "2025-07-11T13:11:30.804Z", "isbn": "1780899475", "GSI1SK": "BOOK#1",
          "name": "The Russian", "current-stock": 12, "GSI1PK": "TYPE#fiction", "price": 12.98,
          "PK": "BOOK#1", "author": "James Patterson and James O. Born", "type": "fiction", "SK": "METADATA"}
book_2 = {k: v for k, v in book_1.items() if k != "isbn"}
book_2.update({"id": 2, "name": "Just as I Am", "author": "Cicely Tyson", "available": False,
               "current-stock": 0, "price": 20.33, "type": "non-fiction"})
internal = {f"internal field exposed: {k}" for k in INTERNAL}
assert set(validate_book(book_1)) == internal, validate_book(book_1)
assert set(validate_book(book_2)) == internal | {"missing field isbn"}, validate_book(book_2)
clean = {k: v for k, v in book_1.items() if k in REQUIRED}
assert validate_book(clean) == [], validate_book(clean)
assert set(validate_book({**clean, "id": True, "price": "12.98"})) == {"wrong type for id", "wrong type for price"}
assert validate_book({**clean, "price": 0}) == ["invalid price"]
assert validate_book({**clean, "type": "poetry"}) == ["unknown book type"]
assert len(validate_book({})) == len(REQUIRED)
print("Challenge 2: all tests passed")   # → Challenge 2: all tests passed
