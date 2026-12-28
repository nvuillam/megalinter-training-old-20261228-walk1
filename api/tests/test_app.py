"""Tests of the command and of the request handler."""

import json
import runpy
import sys

from patchwork import app


def test_missing_repository_prints_the_usage(monkeypatch):
    """Without a repository, the command explains how to call it."""
    monkeypatch.setattr(sys, "argv", ["patchwork.app"])
    monkeypatch.delitem(sys.modules, "patchwork.app", raising=False)
    message = ""

    try:
        runpy.run_module("patchwork.app", run_name="__main__")
    except SystemExit as stop:
        message = str(stop.code)

    assert "Usage:" in message


def test_number_of_suggested_reviewers(monkeypatch):
    """The caller chooses how many reviewers to get, three by default."""
    pulls = [(n, "Change", name) for n, name in enumerate("abcde")]
    monkeypatch.setattr(app, "find_pull_requests", lambda repo: pulls)

    def suggested(**options):
        answer = app.handle_request("octo/demo", **options)
        return json.loads(answer)["suggestions"]

    assert len(suggested()) == 3
    assert len(suggested(count=1)) == 1
    assert len(suggested(count=5)) == 5
