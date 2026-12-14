"""Database initialization, versioned migrations, and persistence tests."""
from pathlib import Path
import sqlite3

from database.init_db import init_db
from database.migrations import apply_migrations
from orchestrator.state_manager import StateManager
from tests.helpers import tmpdir


def test_init_db_seeds_projects_and_runs_migrations():
    with tmpdir() as tmp:
        db = Path(tmp) / "crisis.db"
        init_db(db)
        conn = sqlite3.connect(db)
        versions = [r[0] for r in conn.execute("SELECT version FROM schema_migrations ORDER BY version").fetchall()]
        projects = conn.execute("SELECT COUNT(*) FROM projects").fetchone()[0]
        scenarios = conn.execute("SELECT COUNT(*) FROM scenarios").fetchone()[0]
        tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
        conn.close()
        assert versions == [1, 2, 3]
        assert projects == 3
        assert scenarios == 3
        assert "source_verification_history" in tables


def test_migrations_are_idempotent():
    with tmpdir() as tmp:
        db = Path(tmp) / "m.db"
        init_db(db)
        conn = sqlite3.connect(db)
        second = apply_migrations(conn)
        conn.close()
        assert second == []


def test_state_manager_persists_all_entities_and_never_stores_api_keys():
    with tmpdir() as tmp:
        db = Path(tmp) / "s.db"
        sm = StateManager(db)
        proj = sm.create_project(
            {
                "project_name": "Test Synthetic Org",
                "sop_title": "Test Crisis SOP",
                "organization_type": "Community Helpline",
                "jurisdiction": "UNSPECIFIED",
                "sop_scope": "Synthetic training scope.",
                "required_chapters": ["triage", "escalation", "handoff", "privacy"],
                "roles": ["Responder", "Lead"],
            }
        )
        assert proj["project_id"].startswith("proj-")
        assert len(sm.list_projects()) == 1

        sm.save_settings({"provider": "mock", "gemini_api_key": "gm-should-not-persist"})
        saved = sm.get_settings()
        assert saved["provider"] == "mock"
        assert "gemini_api_key" not in saved
        sm.close()
