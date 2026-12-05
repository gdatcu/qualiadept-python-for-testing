# Starter code – Challenge 4
class PromoWidget:
    CODES = {"QA10": 10, "QA20": 20}          # code -> discount percentage

    def __init__(self):
        self.applied = None

    def apply(self, code: str) -> bool:
        code = code.strip().upper()
        if code in self.CODES:
            self.applied = code
            return True
        return False                            # an invalid code does not cancel a valid one already applied

    @property
    def discount_percent(self) -> int:
        return self.CODES.get(self.applied, 0)


class CartWidget:
    def __init__(self):
        # 1. Its own list of lines: (product, unit price, quantity)
        pass

    def add(self, product: str, unit_price: float, quantity: int = 1) -> None:
        pass

    @property
    def subtotal(self) -> float:
        # 2. The sum of price × quantity, rounded to 2 decimals
        pass

    def __len__(self) -> int:
        # 3. The total number of pieces in the cart
        pass

    def __contains__(self, product: str) -> bool:
        pass


class CheckoutPage:
    def __init__(self):
        # 4. Composition: self.cart (CartWidget) and self.promo (PromoWidget)
        pass

    @property
    def total(self) -> float:
        # 5. Subtotal minus the promotional discount, rounded to 2 decimals
        pass

# Verification tests (uncomment them once you complete the code):
# # Verification tests – Challenge 4
# page = CheckoutPage()
# assert isinstance(page.cart, CartWidget) and isinstance(page.promo, PromoWidget)
# page.cart.add("Laptop", 4299.0)
# page.cart.add("Mouse", 49.9, 2)
# assert len(page.cart) == 3
# assert "Mouse" in page.cart and "Monitor" not in page.cart
# assert page.cart.subtotal == 4398.8
# assert page.total == 4398.8
# assert page.promo.apply(" qa10 ") is True
# assert page.total == 3958.92
# assert page.promo.apply("FAKE") is False and page.total == 3958.92
# assert CheckoutPage().total == 0.0                       # a new page has an empty cart
# print("Challenge 4: all tests passed")   # → Challenge 4: all tests passed
