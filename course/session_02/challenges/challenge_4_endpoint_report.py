# Starter code – Challenge 4
from collections import defaultdict

def summarize_requests(entries: list, sla_ms: int) -> dict:
    # 1. Group the entries by endpoint (defaultdict(list))
    # 2. For each group compute count, errors, max_ms, sla_breaches
    # 3. Return a dictionary with the endpoints sorted alphabetically
    pass

# Verification tests (uncomment them after you write your solution):
# # Verification tests – Challenge 4
# log = [
#     {"endpoint": "/orders", "status": 200, "ms": 640},
#     {"endpoint": "/login",  "status": 200, "ms": 95},
#     {"endpoint": "/orders", "status": 503, "ms": 3010},
#     {"endpoint": "/orders", "status": 201, "ms": 1000},
#     {"endpoint": "/login",  "status": 401, "ms": 88},
#     {"endpoint": "/books",  "status": 200, "ms": 1500},
# ]
# rep = summarize_requests(log, sla_ms=1000)
# assert list(rep) == ["/books", "/login", "/orders"]
# assert rep["/orders"] == {"count": 3, "errors": 1, "max_ms": 3010, "sla_breaches": 1}
# assert rep["/login"] == {"count": 2, "errors": 0, "max_ms": 95, "sla_breaches": 0}
# assert rep["/books"]["sla_breaches"] == 1
# assert summarize_requests([], 500) == {}
# print("Challenge 4: all tests passed")   # → Challenge 4: all tests passed
