"""Automated tests for the Session 4 challenges. Run with: pytest -q"""
import importlib

def test_challenge_1():
    globals().update(vars(importlib.import_module('solutions.solution_1_login_page')))
    driver = FakeLoginDriver()
    page = LoginPage(driver)
    assert page.is_logged_in is False and page.attempts == 0
    assert page.perform_login("Admin", "wrong") is False
    assert page.perform_login("Admin", "admin123") is True
    assert page.is_logged_in is True and page.attempts == 2
    assert driver.clicks == ["button[type='submit']", "button[type='submit']"]
    try:
        page.perform_login("", "admin123")
        raise AssertionError("ValueError was expected")
    except ValueError:
        pass
    assert page.attempts == 2                      # the invalid attempt did not reach the driver
    assert LoginPage(FakeLoginDriver()).is_logged_in is False   # the state does not leak between objects

def test_challenge_2():
    globals().update(vars(importlib.import_module('solutions.solution_2_catalog_page')))
    page = ProductCatalogPage("https://shop.test/")
    assert page.base_url == "https://shop.test"
    page.add_product("Mouse", 49.9)
    page.add_product("Laptop", 4299.0)
    page.add_product("Monitor", 899.0, in_stock=False)
    assert page.filter_in_stock() == ["Laptop", "Mouse"]
    assert page.logs == ["[ProductCatalogPage] Added: Mouse", "[ProductCatalogPage] Added: Laptop",
                         "[ProductCatalogPage] Added: Monitor", "[ProductCatalogPage] Filtered: 2 in stock"]
    assert ProductCatalogPage("https://shop.test").filter_in_stock() == []    # no inherited products
    try:
        page.add_product("Cable", -5)
        raise AssertionError("ValueError was expected")
    except ValueError:
        pass

def test_challenge_3():
    globals().update(vars(importlib.import_module('solutions.solution_3_api_response')))
    raw = {"status": 201, "json": {"id": 7, "order": {"items": [{"sku": "QA-01", "qty": 2}]}}, "time_ms": 87}
    response = ApiResponse.from_dict(raw)
    assert response.status_code == 201 and response.elapsed_ms == 87
    assert response.is_success
    assert not ApiResponse(404).is_success and not ApiResponse(302).is_success
    assert response.get("order.items.0.sku") == "QA-01"
    assert response.get("order.items.5.sku", "missing") == "missing"
    assert response.get("id") == 7 and response.get("does.not.exist") is None
    same_body = {"id": 7, "order": {"items": [{"sku": "QA-01", "qty": 2}]}}
    assert response == ApiResponse(201, same_body, elapsed_ms=999)      # the time does not matter
    assert response != ApiResponse(200, same_body)
    assert repr(response) == "ApiResponse(status=201, keys=['id', 'order'])"
    first, second = ApiResponse(200), ApiResponse(200)
    first.body["x"] = 1
    assert second.body == {}                                           # no shared default dictionary

def test_challenge_4():
    globals().update(vars(importlib.import_module('solutions.solution_4_checkout_composition')))
    page = CheckoutPage()
    assert isinstance(page.cart, CartWidget) and isinstance(page.promo, PromoWidget)
    page.cart.add("Laptop", 4299.0)
    page.cart.add("Mouse", 49.9, 2)
    assert len(page.cart) == 3
    assert "Mouse" in page.cart and "Monitor" not in page.cart
    assert page.cart.subtotal == 4398.8
    assert page.total == 4398.8
    assert page.promo.apply(" qa10 ") is True
    assert page.total == 3958.92
    assert page.promo.apply("FAKE") is False and page.total == 3958.92
    assert CheckoutPage().total == 0.0                       # a new page has an empty cart

