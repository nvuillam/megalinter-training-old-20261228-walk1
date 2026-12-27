import runpy
import sys

import pytest


def test_missing_repository_prints_the_usage(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["patchwork.app"])

    with pytest.raises(SystemExit, match="Usage:"):
        runpy.run_module("patchwork.app", run_name="__main__")
