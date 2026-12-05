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
        self._lines = []

    def add(self, product: str, unit_price: float, quantity: int = 1) -> None:
        self._lines.append((product, unit_price, quantity))

    @property
    def subtotal(self) -> float:
        return round(sum(price * qty for _, price, qty in self._lines), 2)

    def __len__(self) -> int:
        return sum(qty for _, _, qty in self._lines)

    def __contains__(self, product: str) -> bool:
        return any(name == product for name, _, _ in self._lines)


class CheckoutPage:
    def __init__(self):
        self.cart = CartWidget()
        self.promo = PromoWidget()

    @property
    def total(self) -> float:
        discount = self.cart.subtotal * self.promo.discount_percent / 100
        return round(self.cart.subtotal - discount, 2)
