"""Challenge 2, pytest version: the generator becomes a real fixture."""
import pytest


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
    created = []
    try:
        for name in usernames:
            store.create(name)
            created.append(name)
    except Exception:
        for name in reversed(created):
            store.delete(name)
        raise
    yield list(created)
    for name in reversed(created):
        store.delete(name)


@pytest.fixture
def store():
    return UserStore()


@pytest.fixture
def temp_users(store):
    yield from temporary_users(store, ["ana", "ion"])


def test_temporary_users_exist_during_the_test(store, temp_users):
    assert temp_users == ["ana", "ion"]
    assert set(store.users) == {"ana", "ion"}


def test_failed_setup_leaves_nothing_behind(store):
    store.create("ion")
    gen = temporary_users(store, ["ana", "ion"])
    with pytest.raises(ValueError, match="already exists"):
        next(gen)
    assert set(store.users) == {"ion"}
