# Starter code – Challenge 2
class BasePage:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.logs = []

    def log_action(self, message: str) -> None:
        self.logs.append(f"[{type(self).__name__}] {message}")


class ProductCatalogPage(BasePage):
    def __init__(self, base_url: str):
        # 1. Call the parent's constructor
        # 2. Create the product list (one for each page!)
        pass

    def add_product(self, name: str, price: float, in_stock: bool = True) -> None:
        # 3. A negative price -> ValueError; otherwise add {"name", "price", "in_stock"}
        # 4. log_action(f"Added: {name}")
        pass

    def filter_in_stock(self) -> list:
        # 5. The names of the products in stock, sorted alphabetically; log_action(f"Filtered: {n} in stock")
        pass

# Verification tests (uncomment them once you complete the code):
# # Verification tests – Challenge 2
# page = ProductCatalogPage("https://shop.test/")
# assert page.base_url == "https://shop.test"
# page.add_product("Mouse", 49.9)
# page.add_product("Laptop", 4299.0)
# page.add_product("Monitor", 899.0, in_stock=False)
# assert page.filter_in_stock() == ["Laptop", "Mouse"]
# assert page.logs == ["[ProductCatalogPage] Added: Mouse", "[ProductCatalogPage] Added: Laptop",
#                      "[ProductCatalogPage] Added: Monitor", "[ProductCatalogPage] Filtered: 2 in stock"]
# assert ProductCatalogPage("https://shop.test").filter_in_stock() == []    # no inherited products
# try:
#     page.add_product("Cable", -5)
#     raise AssertionError("ValueError was expected")
# except ValueError:
#     pass
# print("Challenge 2: all tests passed")   # → Challenge 2: all tests passed
