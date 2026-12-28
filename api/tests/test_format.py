"""Tests of the text formatting helpers."""

from patchwork.format import format_reviewers


def test_names_are_comma_separated():
    """Names are listed in order, separated by commas."""
    assert format_reviewers(["maya", "tomas"]) == "maya, tomas"


def test_no_reviewer():
    """An empty list has its own text."""
    assert format_reviewers([]) == "No reviewer"
