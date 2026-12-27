import runpy
import sys


def test_missing_repository_prints_the_usage(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["patchwork.app"])
    message = ""

    try:
        runpy.run_module("patchwork.app", run_name="__main__")
    except SystemExit as stop:
        message = str(stop.code)

    assert "Usage:" in message
