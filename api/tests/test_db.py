"""Tests of the database access."""

import sqlite3

from patchwork import db


def test_repository_name_is_not_read_as_sql(tmp_path, monkeypatch):
    """A repository name can not change the query."""
    database = str(tmp_path / "patchwork.db")
    connection = sqlite3.connect(database)
    with connection:
        connection.execute("CREATE TABLE pull_requests(id, title, author, repo, state)")
        connection.execute(
            "INSERT INTO pull_requests VALUES (1, 'Fix', 'maya', 'octo/demo', 'open')"
        )
    connection.close()
    monkeypatch.setattr(db, "DATABASE", database)

    assert db.find_pull_requests("octo/demo") == [(1, "Fix", "maya")]
    assert db.find_pull_requests("' OR 1=1 --") == []
