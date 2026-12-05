# Starter code – Challenge 1
def filter_high_value_orders(orders: list, min_total: float) -> list:
    # 1. Keep only the orders with status "completed"
    # 2. ...and with a total greater than or equal to min_total
    # 3. Extract order_id and return the list sorted in ascending order
    pass

# Verification tests (uncomment them after you write your solution):
# # Verification tests – Challenge 1
# orders = [
#     {"order_id": "ORD-104", "status": "completed", "total": 1250.0},
#     {"order_id": "ORD-101", "status": "completed", "total": 499.99},
#     {"order_id": "ORD-107", "status": "pending",   "total": 3000.0},
#     {"order_id": "ORD-102", "status": "completed", "total": 500.0},
#     {"order_id": "ORD-109", "status": "cancelled", "total": 800.0},
# ]
# assert filter_high_value_orders(orders, 500) == ["ORD-102", "ORD-104"]
# assert filter_high_value_orders(orders, 2000) == []
# assert filter_high_value_orders([], 100) == []
# assert filter_high_value_orders(orders, 0) == ["ORD-101", "ORD-102", "ORD-104"]
# print("Challenge 1: all tests passed")   # → Challenge 1: all tests passed
