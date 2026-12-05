# Starter code – Challenge 2
class UserStore:
    def __init__(self):
        self.users = {}
        self.log = []

    def create(self, username):
        if username in self.users:
            raise ValueError(f"{username} already exists")
        self.users[username] = {"username": username}
        self.log.append(f"create {username}")

    def delete(self, username):
        self.users.pop(username, None)
        self.log.append(f"delete {username}")


def temporary_users(store, usernames):
    """Generator fixture: creates the users, hands them to the test, then deletes them in reverse order."""
    # 1. create each user in `usernames` and remember what you created
    # 2. if a creation fails, delete what you already created and re-raise the error
    # 3. yield the list of created users
    # 4. after yield: delete them in the REVERSE order of creation
    pass


# Solution to Challenge 2
def temporary_users(store, usernames):
    created = []
    try:
        for name in usernames:
            store.create(name)
            created.append(name)
    except Exception:
        for name in reversed(created):     # setup failed halfway: clean up what we managed to create
            store.delete(name)
        raise
    yield list(created)
    for name in reversed(created):         # teardown: in the reverse order of creation
        store.delete(name)


# Verification tests – Challenge 2
store = UserStore()
gen = temporary_users(store, ["ana", "ion"])
created = next(gen)                               # SETUP, exactly like pytest
assert created == ["ana", "ion"]
assert set(store.users) == {"ana", "ion"}
next(gen, None)                                   # TEARDOWN
assert store.users == {}
assert store.log == ["create ana", "create ion", "delete ion", "delete ana"]

store2 = UserStore()
gen2 = temporary_users(store2, ["tester"])
next(gen2)
try:
    raise AssertionError("the test failed")        # we simulate a failed test
except AssertionError:
    pass
finally:
    next(gen2, None)                              # pytest runs the teardown anyway
assert store2.users == {}

store3 = UserStore()
store3.create("ion")                              # "ion" already exists
gen3 = temporary_users(store3, ["ana", "ion"])
try:
    next(gen3)
    raise AssertionError("ValueError expected")
except ValueError:
    pass
assert set(store3.users) == {"ion"}, "ana must be deleted when the setup fails halfway"
print("Challenge 2: all tests passed")   # → Challenge 2: all tests passed
