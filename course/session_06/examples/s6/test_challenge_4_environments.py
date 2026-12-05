"""Challenge 4, pytest version: environment priority and the production fence."""
import pytest

VALID_ENVS = ("dev", "staging", "prod")
PROTECTED_ENVS = {"prod"}


def resolve_env(cli_value=None, environ=None):
    environ = {} if environ is None else environ
    env = (cli_value or environ.get("QA_ENV") or "staging").strip().lower()
    if env not in VALID_ENVS:
        raise ValueError(f"Unknown environment: {env!r}")
    return env


def ensure_writable(env_name, read_only=False):
    if env_name in PROTECTED_ENVS or read_only:
        raise PermissionError(f"Environment {env_name!r} is protected: destructive tests do not run here")
    return env_name


@pytest.mark.parametrize(
    "cli_value, environ, expected",
    [
        (None, None, "staging"),
        (None, {"QA_ENV": "dev"}, "dev"),
        ("prod", {"QA_ENV": "dev"}, "prod"),
        ("  STAGING ", None, "staging"),
        (None, {"QA_ENV": ""}, "staging"),
    ],
    ids=["default", "from-QA_ENV", "cli-wins", "normalised", "empty-QA_ENV"],
)
def test_resolve_env(cli_value, environ, expected):
    assert resolve_env(cli_value, environ) == expected


def test_unknown_env_is_rejected():
    with pytest.raises(ValueError, match="Unknown environment"):
        resolve_env("productie")


@pytest.mark.parametrize("env_name, read_only", [("prod", False), ("staging", True)], ids=["prod", "staging-read-only"])
def test_protected_env_refuses_destructive_tests(env_name, read_only):
    with pytest.raises(PermissionError):
        ensure_writable(env_name, read_only)


@pytest.mark.parametrize("env_name", ["dev", "staging"])
def test_writable_env_is_allowed(env_name):
    assert ensure_writable(env_name) == env_name
