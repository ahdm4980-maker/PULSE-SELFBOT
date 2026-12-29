"""Subscription records and access checks."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from modules.database import connection


def create_subscription(
    user_id: int,
    plan_code: str,
    starts_at: datetime,
    expires_at: datetime,
    status: str = "pending",
) -> int:
    """Create a subscription record; payment verification is intentionally separate."""
    if not plan_code.strip():
        raise ValueError("plan_code is required")
    if starts_at.tzinfo is None or expires_at.tzinfo is None:
        raise ValueError("Subscription timestamps must be timezone-aware")
    if expires_at <= starts_at:
        raise ValueError("expires_at must be later than starts_at")
    if status not in {"pending", "active", "expired", "cancelled"}:
        raise ValueError("Unsupported subscription status")

    with connection() as conn:
        cur = conn.execute(
            "INSERT INTO subscriptions "
            "(user_id, plan_code, status, starts_at, expires_at) "
            "VALUES (?, ?, ?, ?, ?)",
            (
                user_id,
                plan_code.strip(),
                status,
                starts_at.astimezone(timezone.utc).isoformat(),
                expires_at.astimezone(timezone.utc).isoformat(),
            ),
        )
        return int(cur.lastrowid)


def get_active_subscription(user_id: int) -> dict[str, Any] | None:
    """Return the latest currently-active subscription for this user only."""
    now = datetime.now(timezone.utc).isoformat()
    with connection() as conn:
        row = conn.execute(
            "SELECT id, user_id, plan_code, status, starts_at, expires_at "
            "FROM subscriptions "
            "WHERE user_id = ? AND status = 'active' "
            "AND starts_at <= ? AND expires_at > ? "
            "ORDER BY expires_at DESC LIMIT 1",
            (user_id, now, now),
        ).fetchone()
        return dict(row) if row else None


def set_subscription_status(subscription_id: int, status: str) -> bool:
    """Set a subscription state after a trusted administrative/payment check."""
    if status not in {"pending", "active", "expired", "cancelled"}:
        raise ValueError("Unsupported subscription status")
    with connection() as conn:
        cur = conn.execute(
            "UPDATE subscriptions SET status = ? WHERE id = ?",
            (status, subscription_id),
        )
        return cur.rowcount == 1
