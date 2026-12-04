"""
================================================================================
MODULE    : Database layer (sqlite, thread-safe per call)
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from typing import Iterator

DEFAULT_DB_DIR = os.getenv("AWSAN_DB_DIR", "databases")

SCHEMA = {
    "company.db": [
        """CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            payload TEXT,
            source TEXT,
            created_at TEXT NOT NULL
        )""",
        """CREATE TABLE IF NOT EXISTS approvals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            department TEXT,
            agent_id TEXT,
            action_key TEXT NOT NULL,
            summary TEXT,
            payload TEXT,
            status TEXT NOT NULL DEFAULT 'pending',
            requested_at TEXT NOT NULL,
            decided_at TEXT,
            decided_by TEXT,
            result TEXT
        )""",
        """CREATE TABLE IF NOT EXISTS agent_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            agent_id TEXT,
            agent_name TEXT,
            event_name TEXT,
            status TEXT,
            detail TEXT,
            created_at TEXT NOT NULL
        )""",
    ],
    "customers.db": [
        """CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT, email TEXT, phone TEXT, company TEXT,
            need TEXT, source TEXT,
            intent_score INTEGER, status TEXT,
            assigned_agent TEXT, updated_at TIMESTAMP
        )""",
    ],
    "projects.db": [
        """CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client TEXT, service_type TEXT,
            deadline DATE, health_score INTEGER,
            status TEXT, progress INTEGER DEFAULT 0, created_at TEXT,
            source TEXT
        )""",
    ],
    "money.db": [
        """CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client TEXT, amount REAL,
            ad_source TEXT, invoice_status TEXT,
            created_at TIMESTAMP
        )""",
    ],
}


def utcnow() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


class Database:
    """Small helper that opens short-lived sqlite connections."""

    def __init__(self, base_dir: str | None = None):
        self.base_dir = base_dir or DEFAULT_DB_DIR
        os.makedirs(self.base_dir, exist_ok=True)

    def path(self, name: str) -> str:
        return os.path.join(self.base_dir, name)

    @contextmanager
    def connect(self, name: str) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.path(name), timeout=15, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def init_all(self) -> None:
        for db_name, statements in SCHEMA.items():
            with self.connect(db_name) as conn:
                for statement in statements:
                    conn.execute(statement)
                if db_name == "projects.db":
                    try:  # additive migration for older databases
                        conn.execute("ALTER TABLE projects ADD COLUMN source TEXT")
                    except sqlite3.OperationalError:
                        pass

    def query(self, name: str, sql: str, params: tuple = ()) -> list[dict]:
        with self.connect(name) as conn:
            rows = conn.execute(sql, params).fetchall()
            return [dict(r) for r in rows]

    def execute(self, name: str, sql: str, params: tuple = ()) -> int:
        with self.connect(name) as conn:
            cur = conn.execute(sql, params)
            return int(cur.lastrowid or 0)
