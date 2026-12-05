"""Session 4 – the examples from Chapter 6 (run and verified)."""

# -------------------- Example 1 --------------------
class Base: ...
class Page(Base): ...
class FormPage(Page): ...
class SecurePage(FormPage): ...
class AiGeneratedLoginPage(SecurePage): ...

class LoginPage: ...          # in reality it would inherit directly from BasePage

depth = len(AiGeneratedLoginPage.mro()) - 1      # without the class itself
print(f"Levels above the AI-generated page: {depth}")   # → Levels above the AI-generated page: 5
print(f"Levels above the recommended page: {len(LoginPage.mro()) - 1}")   # → Levels above the recommended page: 1

# -------------------- Example 2 --------------------
class Driver:
    def __init__(self):
        self.cart = []

shared_driver = Driver()            # ❌ created only once, when the module is imported

def test_add_laptop():
    shared_driver.cart.append("Laptop")
    assert shared_driver.cart == ["Laptop"]

def test_cart_empty_at_start():
    assert shared_driver.cart == [], f"the cart is not empty: {shared_driver.cart}"

for test in (test_cart_empty_at_start, test_add_laptop, test_cart_empty_at_start):
    try:
        test()
        print("PASSED", test.__name__)
    except AssertionError as error:
        print("FAILED", test.__name__, "-", error)
# → PASSED test_cart_empty_at_start
# → PASSED test_add_laptop
# → FAILED test_cart_empty_at_start - the cart is not empty: ['Laptop']
