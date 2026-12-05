"""Framework configuration, read from environment variables.

The defaults target the public OrangeHRM demo, so the tests run out of the box.
In CI, the same values come from the repository secrets.
"""
from __future__ import annotations

import os
from dataclasses import dataclass

TRUE_VALUES = {"1", "true", "yes", "on", "da"}


def as_bool(value: str | None, default: bool) -> bool:
    """Turns the text of an environment variable into a bool."""
    if value is None or value.strip() == "":
        return default
    return value.strip().lower() in TRUE_VALUES


@dataclass(frozen=True)
class Settings:
    base_url: str = "https://opensource-demo.orangehrmlive.com"
    username: str = "Admin"
    password: str = "admin123"
    headless: bool = True
    timeout: float = 8.0
    window_width: int = 1440
    window_height: int = 900

    @classmethod
    def from_env(cls, env: dict | None = None) -> Settings:
        env = os.environ if env is None else env
        return cls(
            base_url=env.get("HRM_BASE_URL", cls.base_url).rstrip("/"),
            username=env.get("HRM_USER", cls.username),
            password=env.get("HRM_PASS", cls.password),
            headless=as_bool(env.get("HEADLESS"), True),
            timeout=float(env.get("UI_TIMEOUT", cls.timeout)),
        )
