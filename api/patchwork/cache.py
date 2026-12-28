"""Caches the reviewer suggestions of a repository for a few minutes."""

import hashlib
import time

import yaml

_CACHE: dict[str, tuple[float, list]] = {}


def cache_key(repo, author):
    """Key of the suggestions of one author on one repository."""
    return hashlib.sha256(f"{repo}:{author}".encode()).hexdigest()


def load_rules(path):
    """Read the rules file, as plain data only."""
    with open(path, encoding="utf-8") as rules:
        return yaml.safe_load(rules)


def remember(repo, author, suggestions):
    """Keep the suggestions with the time they were made."""
    _CACHE[cache_key(repo, author)] = (time.time(), suggestions)
