import subprocess
import sys
from pathlib import Path


def test_missing_repository_prints_the_usage():
    result = subprocess.run(
        [sys.executable, "-m", "patchwork.app"],
        cwd=Path(__file__).parents[1],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1
    assert "Usage:" in result.stderr
