"""Session 4 – the examples from Chapter 1 (run and verified)."""

# -------------------- Example 1 --------------------
# Three "procedural" tests: each one repeats the same selectors
def test_login_admin(driver):
    driver.type("input[name='username']", "Admin")
    driver.type("input[name='password']", "admin123")
    driver.click("button[type='submit']")

def test_login_wrong_password(driver):
    driver.type("input[name='username']", "Admin")
    driver.type("input[name='password']", "wrong")
    driver.click("button[type='submit']")

def test_login_empty_field(driver):
    driver.type("input[name='username']", "")
    driver.click("button[type='submit']")

print("3 tests defined")   # → 3 tests defined

# -------------------- Example 2 --------------------
class TestUser:
    """A test user, with its data and its actions."""

    def __init__(self, username: str, email: str, role: str = "viewer"):
        # Instance attributes: every user has its own values
        self.username = username
        self.email = email
        self.role = role
        self.is_authenticated = False

    def login(self) -> None:
        """Simulates the user's login."""
        self.is_authenticated = True
        print(f"User '{self.username}' logged in as {self.role}.")


admin_user = TestUser(username="andrei_admin", email="admin@qa.ro", role="admin")
tester_user = TestUser(username="elena_qa", email="elena@qa.ro")

admin_user.login()                    # → User 'andrei_admin' logged in as admin.
print(admin_user.is_authenticated)    # → True
print(tester_user.is_authenticated)   # → False
print(type(tester_user).__name__)     # → TestUser
print(tester_user.role)               # → viewer

# -------------------- Example 3 --------------------
class TestUser:
    def __init__(self, username: str):
        self.username = username
        self.is_authenticated = False

    def login(self) -> None:
        self.is_authenticated = True


user = TestUser("elena_qa")
user.login()               # the usual form
TestUser.login(user)       # exactly the same call, written "in full"
print(user.is_authenticated)        # → True
print(type(user).login is TestUser.login)  # → True  (the method lives in the class)

# -------------------- Example 4 --------------------
class Broken:
    def login():            # self is missing
        return "ok"

try:
    Broken().login()
except TypeError as error:
    print(error)   # → Broken.login() takes 0 positional arguments but 1 was given

# -------------------- Example 5 --------------------
# ❌ DANGEROUS: the list belongs to the class, so it is shared by every session!
class BrokenSession:
    visited_urls = []

s1 = BrokenSession()
s1.visited_urls.append("/dashboard")

s2 = BrokenSession()
print(s2.visited_urls)                        # → ['/dashboard']
print(s1.visited_urls is s2.visited_urls)     # → True

# -------------------- Example 6 --------------------
# ✅ CORRECT: the list is created in __init__, one for every object
class SafeSession:
    BASE_URL = "https://opensource-demo.orangehrmlive.com"   # a constant: fine as a class attribute

    def __init__(self):
        self.visited_urls = []

    def visit(self, path: str) -> None:
        self.visited_urls.append(self.BASE_URL + path)


a = SafeSession()
a.visit("/web/index.php/dashboard/index")
b = SafeSession()
print(len(a.visited_urls), len(b.visited_urls))   # → 1 0
print(SafeSession.BASE_URL == a.BASE_URL)         # → True

# -------------------- Example 7 --------------------
class TestUserBuggy:
    def __init__(self, username: str, roles: list = []):   # ❌ the default list is shared!
        self.username = username
        self.roles = roles

u1 = TestUserBuggy("ana")
u1.roles.append("admin")
u2 = TestUserBuggy("bogdan")
print(u2.roles)   # → ['admin']


class TestUserFixed:
    def __init__(self, username: str, roles: list | None = None):   # ✅
        self.username = username
        self.roles = list(roles) if roles is not None else []

f1 = TestUserFixed("ana")
f1.roles.append("admin")
f2 = TestUserFixed("bogdan")
print(f2.roles)   # → []
