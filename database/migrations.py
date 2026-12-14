"""Versioned SQLite schema migrations."""
from __future__ import annotations

import sqlite3
from datetime import datetime, timezone


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _columns(conn: sqlite3.Connection, table: str) -> set[str]:
    return {row[1] for row in conn.execute(f"PRAGMA table_info({table})").fetchall()}


def _ensure_column(conn: sqlite3.Connection, table: str, col: str, ddl: str) -> None:
    if col not in _columns(conn, table):
        conn.execute(f"ALTER TABLE {table} ADD COLUMN {col} {ddl}")


def _m001_extend_runs_and_tasks(conn: sqlite3.Connection) -> None:
    _ensure_column(conn, "runs", "sop_title", "TEXT DEFAULT ''")
    _ensure_column(conn, "runs", "mock_mode", "INTEGER DEFAULT 1")
    _ensure_column(conn, "runs", "require_human_review", "INTEGER DEFAULT 0")
    _ensure_column(conn, "runs", "human_review_status", "TEXT DEFAULT 'PENDING'")
    _ensure_column(conn, "runs", "reviewer", "TEXT DEFAULT ''")
    _ensure_column(conn, "runs", "reviewer_comments", "TEXT DEFAULT ''")
    _ensure_column(conn, "runs", "reviewed_at", "TEXT")
    _ensure_column(conn, "tasks", "start_time", "TEXT")
    _ensure_column(conn, "tasks", "completion_time", "TEXT")
    _ensure_column(conn, "tasks", "validation_result", "TEXT DEFAULT ''")


def _m002_indexes(conn: sqlite3.Connection) -> None:
    conn.execute("CREATE INDEX IF NOT EXISTS idx_runs_project ON runs(project_id)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_logs_exec ON execution_logs(execution_id)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_sources_exec ON research_sources(execution_id)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_docs_exec ON documents(execution_id)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_val_exec ON validation_reports(execution_id)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_reviews_exec ON human_reviews(execution_id)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_release_exec ON release_reports(execution_id)")


def _m003_strict_citation_policy(conn: sqlite3.Connection) -> None:
    for col, ddl in (
        ("publication_year", "TEXT"),
        ("document_version", "TEXT"),
        ("jurisdiction", "TEXT"),
        ("suggested_provision", "TEXT"),
        ("url_is_landing_page", "INTEGER DEFAULT 0"),
        ("related_claims_json", "TEXT DEFAULT '[]'"),
        ("reviewer_name", "TEXT"),
        ("verified_at", "TEXT"),
        ("review_notes", "TEXT"),
        ("discovered_by", "TEXT DEFAULT 'registry'"),
        ("legal_review_confirmed", "INTEGER DEFAULT 0"),
        ("legal_currency_notes", "TEXT"),
        ("url_check_status", "TEXT"),
        ("url_checked_at", "TEXT"),
        ("notes", "TEXT DEFAULT ''"),
    ):
        _ensure_column(conn, "research_sources", col, ddl)

    for col, ddl in (
        ("citation_warnings_json", "TEXT DEFAULT '[]'"),
        ("claim_traceability_json", "TEXT DEFAULT '[]'"),
        ("unverified_sources_json", "TEXT DEFAULT '[]'"),
    ):
        _ensure_column(conn, "validation_reports", col, ddl)

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS source_verification_history (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          execution_id TEXT NOT NULL,
          source_id TEXT NOT NULL,
          previous_status TEXT,
          new_status TEXT NOT NULL,
          changed_by TEXT NOT NULL,
          actor_type TEXT NOT NULL,
          reason TEXT DEFAULT '',
          provision TEXT DEFAULT '',
          url TEXT DEFAULT '',
          changed_at TEXT NOT NULL
        )
        """
    )
    conn.execute(
        "CREATE INDEX IF NOT EXISTS idx_src_hist_exec ON source_verification_history(execution_id, source_id)"
    )


MIGRATIONS = [
    (1, "extend_runs_and_tasks", _m001_extend_runs_and_tasks),
    (2, "add_indexes", _m002_indexes),
    (3, "strict_citation_policy", _m003_strict_citation_policy),
]


def apply_migrations(conn: sqlite3.Connection) -> list[int]:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS schema_migrations (
          version INTEGER PRIMARY KEY,
          name TEXT NOT NULL,
          applied_at TEXT NOT NULL
        )
        """
    )
    applied = {r[0] for r in conn.execute("SELECT version FROM schema_migrations").fetchall()}
    newly_applied: list[int] = []
    for version, name, fn in MIGRATIONS:
        if version not in applied:
            fn(conn)
            conn.execute(
                "INSERT INTO schema_migrations (version, name, applied_at) VALUES (?,?,?)",
                (version, name, _now()),
            )
            newly_applied.append(version)
    conn.commit()
    return newly_applied
