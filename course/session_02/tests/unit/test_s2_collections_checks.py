"""Automated tests for Session 2. Run with: pytest -q"""
from qa_utils.collections_checks import *  # noqa: F401,F403

def test_challenge_1_high_value_orders():
    orders = [
        {"order_id": "ORD-104", "status": "completed", "total": 1250.0},
        {"order_id": "ORD-101", "status": "completed", "total": 499.99},
        {"order_id": "ORD-107", "status": "pending",   "total": 3000.0},
        {"order_id": "ORD-102", "status": "completed", "total": 500.0},
        {"order_id": "ORD-109", "status": "cancelled", "total": 800.0},
    ]
    assert filter_high_value_orders(orders, 500) == ["ORD-102", "ORD-104"]
    assert filter_high_value_orders(orders, 2000) == []
    assert filter_high_value_orders([], 100) == []
    assert filter_high_value_orders(orders, 0) == ["ORD-101", "ORD-102", "ORD-104"]

def test_challenge_2_user_sync():
    primary = ["ana", "dan", "eva", "ion", "mara"]
    secondary = ["dan", "eva", "dan", "ion", "zoe", "eva", "eva"]
    result = find_user_discrepancies(primary, secondary)
    assert result == {"missing_in_secondary": ["ana", "mara"], "duplicates_in_secondary": ["dan", "eva"]}
    assert find_user_discrepancies(["a", "b"], ["b", "a"]) == {"missing_in_secondary": [], "duplicates_in_secondary": []}
    assert find_user_discrepancies([], ["x", "x"]) == {"missing_in_secondary": [], "duplicates_in_secondary": ["x"]}

def test_challenge_3_ui_table_vs_api():
    ui = [
        ("1001", "Ana Pop ", "PAID"),
        ("1002", "Dan Ilie", "PENDING"),
        ("1004", "Eva Rus", "PAID"),
    ]
    api = [
        {"id": 1001, "client": "Ana Pop", "status": "PAID"},
        {"id": 1002, "client": "Dan Ilie", "status": "PAID"},
        {"id": 1003, "client": "Ion Matei", "status": "CANCELLED"},
    ]
    report = compare_table_with_api(ui, api)
    assert report["missing_in_ui"] == [1003]
    assert report["extra_in_ui"] == [1004]
    assert report["mismatched"] == [{"id": 1002, "field": "status", "ui": "PENDING", "api": "PAID"}]
    assert compare_table_with_api([], []) == {"missing_in_ui": [], "extra_in_ui": [], "mismatched": []}

def test_challenge_4_endpoint_report():
    log = [
        {"endpoint": "/orders", "status": 200, "ms": 640},
        {"endpoint": "/login",  "status": 200, "ms": 95},
        {"endpoint": "/orders", "status": 503, "ms": 3010},
        {"endpoint": "/orders", "status": 201, "ms": 1000},
        {"endpoint": "/login",  "status": 401, "ms": 88},
        {"endpoint": "/books",  "status": 200, "ms": 1500},
    ]
    rep = summarize_requests(log, sla_ms=1000)
    assert list(rep) == ["/books", "/login", "/orders"]
    assert rep["/orders"] == {"count": 3, "errors": 1, "max_ms": 3010, "sla_breaches": 1}
    assert rep["/login"] == {"count": 2, "errors": 0, "max_ms": 95, "sla_breaches": 0}
    assert rep["/books"]["sla_breaches"] == 1
    assert summarize_requests([], 500) == {}
