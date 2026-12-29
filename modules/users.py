"""Tenant-safe user records for PULSE-SELFBOT."""
from __future__ import annotations

from typing import Any

from modules.database import connection


def create_user(telegram_user_id: int, display_name: str | None = None) -> int:
    """Create a pending user and return the internal user ID."""
    if telegram_user_id <= 0:
        raise ValueError("telegram_user_id must be a positive integer")
    with connection() as conn:
        cur = conn.execute(
            "INSERT INTO users (telegram_user_id, display_name) VALUES (?, ?)",
            (telegram_user_id, display_name),
        )
        return int(cur.lastrowid)


def get_user(user_id: int) -> dict[str, Any] | None:
    """Fetch one user by internal ID."""
    with connection() as conn:
        row = conn.execute(
            "SELECT id, telegram_user_id, display_name, status, created_at "
            "FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()
        return dict(row) if row else None


def set_user_status(user_id: int, status: str) -> bool:
    """Update a user's service status."""
    if status not in {"pending", "active", "suspended"}:
        raise ValueError("Unsupported user status")
    with connection() as conn:
        cur = conn.execute(
            "UPDATE users SET status = ? WHERE id = ?",
            (status, user_id),
        )
        return cur.rowcount == 1
