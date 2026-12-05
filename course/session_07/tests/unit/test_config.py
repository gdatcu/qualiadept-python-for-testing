"""Testing the environment configuration with monkeypatch and tmp_path (Session 6, Chapter 6)."""
import json

import pytest

from src.qa_utils.config import VALID_ENVS, load_config, resolve_env


@pytest.mark.parametrize(
    "cli_value, env_var, expected",
    [
        (None, None, "staging"),
        (None, "dev", "dev"),
        ("prod", "dev", "prod"),
        ("  STAGING ", None, "staging"),
    ],
    ids=["default", "from-QA_ENV", "command-line-wins", "normalised"],
)
def test_resolve_env_priority(monkeypatch, cli_value, env_var, expected):
    if env_var is None:
        monkeypatch.delenv("QA_ENV", raising=False)
    else:
        monkeypatch.setenv("QA_ENV", env_var)
    assert resolve_env(cli_value) == expected


def test_unknown_env_is_rejected():
    with pytest.raises(ValueError, match="Unknown environment"):
        resolve_env("productie", environ={})


def test_secret_comes_from_environment(tmp_path, monkeypatch):
    (tmp_path / "dev.json").write_text(json.dumps({
        "base_url": "http://localhost:8080/",
        "api_base_url": "http://localhost:3000",
    }), encoding="utf-8")
    monkeypatch.setenv("QA_ADMIN_PASSWORD", "Secret#2026")
    cfg = load_config("dev", config_dir=tmp_path)
    assert cfg.base_url == "http://localhost:8080"     # the trailing slash was removed
    assert cfg.admin_password == "Secret#2026"
    assert cfg.timeout == 10.0                         # the default value from the code


def test_session_config_is_staging_by_default(config):
    assert config.name == "staging"
    assert config.read_only is False


@pytest.fixture(params=VALID_ENVS)
def env_config(request):
    """Parametrized fixture: every test that requests it runs once per environment."""
    return load_config(request.param, environ={})


def test_every_env_has_a_valid_base_url(env_config):
    assert env_config.base_url.startswith(("https://", "http://localhost"))


def test_every_env_has_a_reasonable_timeout(env_config):
    assert 0 < env_config.timeout <= 30


@pytest.mark.regression
def test_destructive_flow_runs_only_on_writable_env(writable_env, make_user, auth_service):
    make_user("qa.cleanup.check")
    assert auth_service.exists("qa.cleanup.check")
