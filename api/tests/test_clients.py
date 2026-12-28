"""Tests of the cache and of the code host client, without their libraries."""

import importlib
import sys
from types import SimpleNamespace


def load(monkeypatch, module, **stubs):
    """Import a module of patchwork with stand-ins for its libraries."""
    for name, stub in stubs.items():
        monkeypatch.setitem(sys.modules, name, stub)
    monkeypatch.delitem(sys.modules, f"patchwork.{module}", raising=False)
    return importlib.import_module(f"patchwork.{module}")


def test_rules_are_read_as_plain_data(tmp_path, monkeypatch):
    """The rules file can not create Python objects."""
    yaml = SimpleNamespace(safe_load=lambda rules: rules.read())
    cache = load(monkeypatch, "cache", yaml=yaml)
    rules = tmp_path / "rules.yml"
    rules.write_text("limit: 3", encoding="utf-8")

    assert cache.load_rules(rules) == "limit: 3"


def test_code_host_call_has_a_time_limit(monkeypatch):
    """A code host that does not answer can not block the caller."""
    calls = []

    def get(url, **options):
        calls.append((url, options))
        return SimpleNamespace(json=lambda: [])

    client = load(monkeypatch, "github_client", requests=SimpleNamespace(get=get))
    monkeypatch.setenv("PATCHWORK_API_KEY", "test-key")

    assert client.open_pull_requests("octo/demo") == []
    assert calls[0][0].endswith("/repos/octo/demo/pulls?state=open")
    assert calls[0][1]["timeout"] == 10
    assert client.pick_backup_reviewer(["maya"]) == "maya"


def test_code_host_call_needs_the_key_of_the_environment(monkeypatch):
    """Without the environment variable, nothing is sent to the code host."""
    calls = []
    requests = SimpleNamespace(get=lambda url, **options: calls.append(url))
    client = load(monkeypatch, "github_client", requests=requests)
    monkeypatch.delenv("PATCHWORK_API_KEY", raising=False)

    missing = ""
    try:
        client.open_pull_requests("octo/demo")
    except KeyError as error:
        missing = error.args[0]

    assert missing == "PATCHWORK_API_KEY"
    assert not calls
