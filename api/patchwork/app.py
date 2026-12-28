"""Patchwork API: lists the open pull requests and suggests reviewers."""

import json
import sys

from .db import find_pull_requests
from .scoring import suggest_reviewers


def handle_request(repo, author=None, count=3):
    """Return the suggested reviewers of a repository, as JSON."""
    if author is None:
        author = "unknown"
    pulls = find_pull_requests(repo)
    suggestions = suggest_reviewers(pulls, author, count)
    return json.dumps({"repo": repo, "suggestions": suggestions})


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) not in (1, 2) or not all(a.isdecimal() for a in args[1:]):
        sys.exit("Usage: python -m patchwork.app <owner/repository> [count]")
    print(handle_request(args[0], count=int(args[1]) if args[1:] else 3))
