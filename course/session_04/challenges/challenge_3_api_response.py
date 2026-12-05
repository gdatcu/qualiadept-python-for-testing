# Starter code – Challenge 3
class ApiResponse:
    def __init__(self, status_code: int, body: dict | None = None, elapsed_ms: float = 0.0):
        # 1. Store the values; default body = a NEW, empty dictionary
        pass

    @classmethod
    def from_dict(cls, raw: dict) -> "ApiResponse":
        # 2. Build from {"status": ..., "json": ..., "time_ms": ...}
        pass

    @property
    def is_success(self) -> bool:
        # 3. True only for codes 200–299
        pass

    def get(self, path: str, default=None):
        # 4. Walk the body along the dot-separated keys; list indices are numbers
        pass

    def __eq__(self, other):
        # 5. Equal if they have the same status and the same body
        pass

    def __repr__(self) -> str:
        # 6. ApiResponse(status=201, keys=['id', 'order'])
        pass

# Verification tests (uncomment them once you complete the code):
# # Verification tests – Challenge 3
# raw = {"status": 201, "json": {"id": 7, "order": {"items": [{"sku": "QA-01", "qty": 2}]}}, "time_ms": 87}
# response = ApiResponse.from_dict(raw)
# assert response.status_code == 201 and response.elapsed_ms == 87
# assert response.is_success
# assert not ApiResponse(404).is_success and not ApiResponse(302).is_success
# assert response.get("order.items.0.sku") == "QA-01"
# assert response.get("order.items.5.sku", "missing") == "missing"
# assert response.get("id") == 7 and response.get("does.not.exist") is None
# same_body = {"id": 7, "order": {"items": [{"sku": "QA-01", "qty": 2}]}}
# assert response == ApiResponse(201, same_body, elapsed_ms=999)      # the time does not matter
# assert response != ApiResponse(200, same_body)
# assert repr(response) == "ApiResponse(status=201, keys=['id', 'order'])"
# first, second = ApiResponse(200), ApiResponse(200)
# first.body["x"] = 1
# assert second.body == {}                                           # no shared default dictionary
# print("Challenge 3: all tests passed")   # → Challenge 3: all tests passed
