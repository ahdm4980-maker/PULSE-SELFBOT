"""Automated tests for the multi-tenant data foundation."""
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from modules import database, users, subscriptions


class MultiTenantFoundationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.temp_dir.name) / "test.sqlite3")
        self.path_patch = patch.object(database, "DATABASE_PATH", self.db_path)
        self.path_patch.start()
        database.initialize_database()

    def tearDown(self):
        self.path_patch.stop()
        self.temp_dir.cleanup()

    def test_database_initialization_is_idempotent(self):
        database.initialize_database()
        with database.connection() as conn:
            names = {row["name"] for row in conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )}
        self.assertTrue({"users", "subscriptions", "account_links"} <= names)

    def test_users_are_created_and_retrieved_independently(self):
        first = users.create_user(10001, "Customer A")
        second = users.create_user(10002, "Customer B")
        self.assertNotEqual(first, second)
        self.assertEqual(users.get_user(first)["display_name"], "Customer A")
        self.assertEqual(users.get_user(second)["telegram_user_id"], 10002)

    def test_duplicate_telegram_user_is_rejected(self):
        users.create_user(10003)
        with self.assertRaises(Exception):
            users.create_user(10003)

    def test_invalid_user_id_and_status_are_rejected(self):
        with self.assertRaises(ValueError):
            users.create_user(0)
        user_id = users.create_user(10004)
        with self.assertRaises(ValueError):
            users.set_user_status(user_id, "root")

    def test_subscription_access_is_scoped_to_its_owner(self):
        first = users.create_user(10005)
        second = users.create_user(10006)
        now = datetime.now(timezone.utc)
        sub_id = subscriptions.create_subscription(
            first, "basic", now - timedelta(minutes=1),
            now + timedelta(days=7), status="active"
        )
        self.assertEqual(
            subscriptions.get_active_subscription(first)["id"], sub_id
        )
        self.assertIsNone(subscriptions.get_active_subscription(second))

    def test_invalid_subscription_dates_and_status_are_rejected(self):
        user_id = users.create_user(10007)
        now = datetime.now(timezone.utc)
        with self.assertRaises(ValueError):
            subscriptions.create_subscription(
                user_id, "basic", now.replace(tzinfo=None),
                now + timedelta(days=1)
            )
        with self.assertRaises(ValueError):
            subscriptions.create_subscription(
                user_id, "basic", now, now - timedelta(days=1)
            )
        with self.assertRaises(ValueError):
            subscriptions.create_subscription(
                user_id, "basic", now, now + timedelta(days=1),
                status="paid"
            )


if __name__ == "__main__":
    unittest.main()
