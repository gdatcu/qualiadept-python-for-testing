"""Session 4 – the examples from Chapter 2 (run and verified)."""

# -------------------- Example 1 --------------------
class SearchForm:
    def __init__(self):
        self.criteria = {}

    def with_name(self, name: str) -> "SearchForm":
        self.criteria["name"] = name
        return self                      # we return the object, so the chain can continue

    def with_status(self, status: str) -> "SearchForm":
        self.criteria["status"] = status
        return self

    def build_query(self) -> str:
        return "&".join(f"{key}={value}" for key, value in sorted(self.criteria.items()))


query = SearchForm().with_name("Linda").with_status("Full-Time").build_query()
print(query)   # → name=Linda&status=Full-Time

# -------------------- Example 2 --------------------
class ApiTestClient:
    def __init__(self, base_url: str, token: str | None = None):
        self.base_url = base_url.rstrip("/")
        self.token = token

    @property
    def is_authenticated(self) -> bool:
        """Computed on every read: do we have a long enough token?"""
        return bool(self.token and len(self.token) > 10)


client = ApiTestClient("https://simple-books-api.click/", token="eyJhbGciOiJIUzI1NiIsInR5cCI6")
print(client.base_url)            # → https://simple-books-api.click
print(client.is_authenticated)    # → True
client.token = None
print(client.is_authenticated)    # → False

try:
    client.is_authenticated = True    # a property without a setter cannot be overwritten
except AttributeError as error:
    print(error)   # → property 'is_authenticated' of 'ApiTestClient' object has no setter

# -------------------- Example 3 --------------------
class BrowserConfig:
    def __init__(self, timeout_s: float = 10):
        self.timeout_s = timeout_s        # goes through the setter below

    @property
    def timeout_s(self) -> float:
        return self._timeout_s

    @timeout_s.setter
    def timeout_s(self, value: float) -> None:
        if value <= 0:
            raise ValueError(f"timeout_s must be positive, not {value}")
        self._timeout_s = float(value)


config = BrowserConfig()
config.timeout_s = 30
print(config.timeout_s)    # → 30.0
try:
    BrowserConfig(timeout_s=0)
except ValueError as error:
    print(error)   # → timeout_s must be positive, not 0

# -------------------- Example 4 --------------------
class LocatorHelper:
    @staticmethod
    def by_test_id(test_id: str) -> str:
        """Builds the standard data-testid selector."""
        return f"[data-testid='{test_id}']"

    @staticmethod
    def by_name(name: str) -> str:
        return f"input[name='{name}']"


print(LocatorHelper.by_test_id("submit-order-button"))   # → [data-testid='submit-order-button']
print(LocatorHelper.by_name("username"))                 # → input[name='username']

# -------------------- Example 5 --------------------
class TestUser:
    def __init__(self, username: str, email: str, role: str = "viewer"):
        self.username = username
        self.email = email
        self.role = role

    @classmethod
    def from_api(cls, payload: dict) -> "TestUser":
        """Builds a TestUser from the API's JSON response."""
        return cls(username=payload["userName"], email=payload["email"], role=payload.get("role", "viewer"))

    @classmethod
    def admin(cls) -> "TestUser":
        """A "factory" for the most frequently used test user."""
        return cls("Admin", "admin@orangehrm.test", "admin")


api_response = {"userName": "linda.anderson", "email": "linda@orangehrm.test"}
linda = TestUser.from_api(api_response)
print(linda.username, linda.role)   # → linda.anderson viewer
print(TestUser.admin().role)        # → admin

# -------------------- Example 6 --------------------
class UserProfileNaive:
    def __init__(self, user_id: int, email: str):
        self.user_id = user_id
        self.email = email

expected = UserProfileNaive(10, "dan@qa.ro")
actual = UserProfileNaive(10, "dan@qa.ro")
print(expected == actual)   # → False
print(expected)             # prints something like <__main__.UserProfileNaive object at 0x7f…>

# -------------------- Example 7 --------------------
class UserProfile:
    def __init__(self, user_id: int, email: str, role: str):
        self.user_id = user_id
        self.email = email
        self.role = role

    def __repr__(self) -> str:
        return f"UserProfile(user_id={self.user_id}, email={self.email!r}, role={self.role!r})"

    def __str__(self) -> str:
        return f"{self.email} ({self.role})"

    def __eq__(self, other) -> bool:
        if not isinstance(other, UserProfile):
            return NotImplemented
        return (self.user_id, self.email, self.role) == (other.user_id, other.email, other.role)


u1 = UserProfile(10, "dan@qa.ro", "admin")
u2 = UserProfile(10, "dan@qa.ro", "admin")
u3 = UserProfile(10, "dan@qa.ro", "viewer")
print(u1 == u2)       # → True
print(u1 == u3)       # → False
print(repr(u3))       # → UserProfile(user_id=10, email='dan@qa.ro', role='viewer')
print(f"Profile: {u1}")   # → Profile: dan@qa.ro (admin)
assert u1 == u2

# -------------------- Example 8 --------------------
class ShoppingCart:
    def __init__(self):
        self._items = {}          # product name -> quantity

    def add(self, product: str, quantity: int = 1) -> None:
        self._items[product] = self._items.get(product, 0) + quantity

    def __len__(self) -> int:
        return sum(self._items.values())

    def __contains__(self, product: str) -> bool:
        return product in self._items


cart = ShoppingCart()
cart.add("Laptop")
cart.add("Mouse", 2)
print(len(cart))           # → 3
print("Mouse" in cart)     # → True
print("Monitor" in cart)   # → False
assert len(cart) == 3 and "Laptop" in cart

# -------------------- Example 9 --------------------
from dataclasses import dataclass, field

@dataclass
class Employee:
    first_name: str
    last_name: str
    employee_id: str
    skills: list[str] = field(default_factory=list)   # a NEW list for every object

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


e1 = Employee("Linda", "Anderson", "0001")
e2 = Employee("Linda", "Anderson", "0001")
e1.skills.append("SQL")
print(e1)                    # → Employee(first_name='Linda', last_name='Anderson', employee_id='0001', skills=['SQL'])
print(e2.skills)             # → []
print(e1 == Employee("Linda", "Anderson", "0001", ["SQL"]))   # → True
print(e1.full_name)          # → Linda Anderson

# -------------------- Example 10 --------------------
from dataclasses import dataclass, FrozenInstanceError

@dataclass(frozen=True)
class Credentials:
    username: str
    password: str

ADMIN = Credentials("Admin", "admin123")
try:
    ADMIN.password = "something-else"
except FrozenInstanceError as error:
    print(error)                        # → cannot assign to field 'password'
print(len({ADMIN, Credentials("Admin", "admin123")}))   # → 1

# -------------------- Example 11 --------------------
from dataclasses import dataclass, field

@dataclass
class Booking:
    book_id: int
    customer: str
    created_at: str = field(compare=False)   # ignored by ==, but shown in repr

expected = Booking(3, "Ana Pop", created_at="(any)")
actual = Booking(3, "Ana Pop", created_at="2026-12-04T19:55:01Z")
print(actual == expected)   # → True
