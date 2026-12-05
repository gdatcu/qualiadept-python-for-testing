class BasePage:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.logs = []

    def log_action(self, message: str) -> None:
        self.logs.append(f"[{type(self).__name__}] {message}")


class ProductCatalogPage(BasePage):
    def __init__(self, base_url: str):
        super().__init__(base_url)
        self.products = []

    def add_product(self, name: str, price: float, in_stock: bool = True) -> None:
        if price < 0:
            raise ValueError(f"The price cannot be negative: {price}")
        self.products.append({"name": name, "price": price, "in_stock": in_stock})
        self.log_action(f"Added: {name}")

    def filter_in_stock(self) -> list:
        names = sorted(p["name"] for p in self.products if p["in_stock"])
        self.log_action(f"Filtered: {len(names)} in stock")
        return names
