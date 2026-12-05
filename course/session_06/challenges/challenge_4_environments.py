# Starter code – Challenge 4
VALID_ENVS = ("dev", "staging", "prod")
PROTECTED_ENVS = {"prod"}


def resolve_env(cli_value=None, environ=None):
    """Priority: cli_value > environ["QA_ENV"] > "staging"."""
    pass


def ensure_writable(env_name, read_only=False):
    """Raises PermissionError for protected or read_only environments."""
    pass


# Verification tests – Challenge 4
assert resolve_env() == "staging"
assert resolve_env(environ={}) == "staging"
assert resolve_env(environ={"QA_ENV": "dev"}) == "dev"
assert resolve_env("prod", environ={"QA_ENV": "dev"}) == "prod"
assert resolve_env("  STAGING ") == "staging"
assert resolve_env(None, environ={"QA_ENV": ""}) == "staging"
try:
    resolve_env("production")
    raise AssertionError("ValueError expected")
except ValueError:
    pass
assert ensure_writable("dev") == "dev"
assert ensure_writable("staging") == "staging"
for env_name, read_only in [("prod", False), ("staging", True)]:
    try:
        ensure_writable(env_name, read_only)
        raise AssertionError(f"PermissionError expected for {env_name}")
    except PermissionError:
        pass
print("Challenge 4: all tests passed")   # → Challenge 4: all tests passed
