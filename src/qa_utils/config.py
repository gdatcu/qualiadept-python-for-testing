"""Environment configuration (dev / staging / prod) of the test framework.

Priority order for choosing the environment:
1. the command-line option:   pytest --env dev
2. the environment variable:  QA_ENV=dev
3. the default value:         staging
Secrets (passwords, tokens) do NOT live in the JSON files, but in environment variables.
"""
import json
import os
from dataclasses import dataclass
from pathlib import Path

CONFIG_DIR = Path(__file__).resolve().parents[2] / "config"
VALID_ENVS = ("dev", "staging", "prod")
DEFAULT_ENV = "staging"


@dataclass(frozen=True)
class EnvConfig:
    name: str
    base_url: str
    api_base_url: str
    timeout: float
    read_only: bool
    admin_user: str
    admin_password: str | None

    @property
    def is_production(self) -> bool:
        return self.name == "prod"


def resolve_env(cli_value=None, environ=None) -> str:
    environ = os.environ if environ is None else environ
    env = (cli_value or environ.get("QA_ENV") or DEFAULT_ENV).strip().lower()
    if env not in VALID_ENVS:
        raise ValueError(f"Unknown environment: {env!r}. Allowed values: {', '.join(VALID_ENVS)}")
    return env


def load_config(env=None, environ=None, config_dir=CONFIG_DIR) -> EnvConfig:
    environ = os.environ if environ is None else environ
    name = resolve_env(env, environ)
    data = json.loads((Path(config_dir) / f"{name}.json").read_text(encoding="utf-8"))
    return EnvConfig(
        name=name,
        base_url=data["base_url"].rstrip("/"),
        api_base_url=data["api_base_url"].rstrip("/"),
        timeout=float(environ.get("QA_TIMEOUT", data.get("timeout", 10))),
        read_only=bool(data.get("read_only", False)),
        admin_user=data.get("admin_user", "Admin"),
        admin_password=environ.get("QA_ADMIN_PASSWORD"),   # the secret comes from the environment, not from the file
    )
