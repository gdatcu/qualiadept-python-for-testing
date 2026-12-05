"""A simplified authentication service: the "application under test" of Session 6.

Its rules mimic a real HR application (OrangeHRM, for example):
- the username is NOT case-sensitive and ignores leading/trailing spaces;
- the password IS case-sensitive;
- after 3 wrong passwords in a row, the account is locked;
- an unknown user and a wrong password get the SAME message.
"""
import re
from dataclasses import dataclass

MAX_FAILED_ATTEMPTS = 3
# Password: 8–64 characters, at least one lowercase letter, one uppercase letter and one digit.
PASSWORD_RULES = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)[A-Za-z\d!@#$%^&*._-]{8,64}$")


class AuthError(Exception):
    """Authentication error, with a stable code that tests can check."""

    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code


@dataclass
class User:
    username: str
    password: str
    role: str = "ESS"
    active: bool = True
    failed_attempts: int = 0

    @property
    def locked(self) -> bool:
        return self.failed_attempts >= MAX_FAILED_ATTEMPTS


def validate_password(password: str) -> None:
    """Raises ValueError if the password does not follow the security policy."""
    if not PASSWORD_RULES.fullmatch(password or ""):
        raise ValueError("The password must have 8–64 characters, with a lowercase letter, an uppercase letter and a digit")


class AuthService:
    def __init__(self):
        self._users: dict[str, User] = {}
        self._sessions: dict[str, str] = {}   # token -> username
        self._counter = 0

    @staticmethod
    def _key(username: str) -> str:
        return (username or "").strip().lower()

    def register(self, username: str, password: str, role: str = "ESS", active: bool = True) -> User:
        key = self._key(username)
        if not key:
            raise ValueError("The username is required")
        if key in self._users:
            raise ValueError(f"User {key!r} already exists")
        validate_password(password)
        user = User(key, password, role, active)
        self._users[key] = user
        return user

    def delete_user(self, username: str) -> None:
        key = self._key(username)
        self._users.pop(key, None)
        for token in [t for t, u in self._sessions.items() if u == key]:
            del self._sessions[token]

    def exists(self, username: str) -> bool:
        return self._key(username) in self._users

    def login(self, username: str, password: str) -> str:
        key = self._key(username)
        if not key or not password:
            raise AuthError("REQUIRED", "Username and password are required")
        user = self._users.get(key)
        if user is None:
            raise AuthError("INVALID_CREDENTIALS", "Invalid credentials")
        if not user.active:
            raise AuthError("INACTIVE", "The account is disabled")
        if user.locked:
            raise AuthError("LOCKED", "The account is locked")
        if password != user.password:
            user.failed_attempts += 1
            if user.locked:
                raise AuthError("LOCKED", "The account was locked after too many attempts")
            raise AuthError("INVALID_CREDENTIALS", "Invalid credentials")
        user.failed_attempts = 0
        self._counter += 1
        token = f"tok-{self._counter:04d}"
        self._sessions[token] = key
        return token

    def whoami(self, token: str) -> str:
        if token not in self._sessions:
            raise AuthError("INVALID_TOKEN", "Unknown or expired session")
        return self._sessions[token]

    def logout(self, token: str) -> None:
        self._sessions.pop(token, None)

    def active_sessions(self) -> int:
        return len(self._sessions)
