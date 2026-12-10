import io
import json
import sys
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "web"))
import bootstrap


class TransactionConnection:
    """Model ODBC's implicit outer transaction and SQL Server's nested BEGIN."""

    def __init__(self, database, fail_on=None):
        self.database = database
        self.pending = {}
        self.depth = 0
        self.fail_on = fail_on
        self.events = []

    def cursor(self):
        return TransactionCursor(self)

    def commit(self):
        self.events.append("commit")
        if self.fail_on == "commit":
            raise RuntimeError("sensitive-test-commit-detail")
        self.depth -= 1
        if self.depth == 0:
            self.database.update(deepcopy(self.pending))
            self.pending.clear()

    def rollback(self):
        self.events.append("rollback")
        self.depth = 0
        self.pending.clear()

    def close(self):
        self.events.append("close")
        self.depth = 0
        self.pending.clear()


class TransactionCursor:
    def __init__(self, connection):
        self.connection = connection
        self.row = None

    def execute(self, statement):
        conn = self.connection
        if conn.depth == 0:
            conn.depth = 1
        if statement.strip() == "BEGIN TRANSACTION":
            conn.depth += 1
        elif "CREATE TABLE" in statement:
            conn.pending["products"] = deepcopy(conn.database.get("products", []))
        elif "SELECT COUNT(*) FROM dbo.products" in statement:
            self.row = (len(conn.pending.get("products", conn.database.get("products", []))),)
        elif "CREATE USER" in statement:
            conn.pending["user"] = True

    def fetchone(self):
        return self.row

    def executemany(self, statement, rows):
        if self.connection.fail_on == "seed":
            raise RuntimeError("sensitive-test-seed-detail")
        self.connection.pending["products"].extend(rows)

    def close(self):
        pass


class BootstrapTransactionTests(unittest.TestCase):
    def payload(self):
        return io.StringIO(json.dumps({
            "access_token": "test-token",
            "client_id": "00112233-4455-6677-8899-aabbccddeeff",
        }))

    def test_committed_data_is_visible_to_fresh_connection_before_success_log(self):
        database = {}
        conn = TransactionConnection(database)

        def success(*args):
            conn.events.append("success")
            fresh = TransactionConnection(database)
            cursor = fresh.cursor()
            cursor.execute("SELECT COUNT(*) FROM dbo.products")
            self.assertEqual(cursor.fetchone(), (5,))
            self.assertTrue(database["user"])
            self.assertEqual(conn.depth, 0)
            self.assertLess(conn.events.index("commit"), conn.events.index("close"))
            self.assertLess(conn.events.index("close"), conn.events.index("success"))

        with patch.object(bootstrap, "get_db_connection", return_value=conn), \
                patch.object(bootstrap.sys, "stdin", self.payload()), \
                patch.object(bootstrap, "logger") as logger:
            logger.info.side_effect = success
            self.assertEqual(bootstrap.main(), 0)
            logger.info.assert_called_once()
            logger.error.assert_not_called()
        self.assertNotIn("rollback", conn.events)

    def test_seed_or_commit_failure_rolls_back_without_persistence_or_success_log(self):
        for failure in ("seed", "commit"):
            with self.subTest(failure=failure):
                database = {}
                conn = TransactionConnection(database, fail_on=failure)
                with patch.object(bootstrap, "get_db_connection", return_value=conn), \
                        patch.object(bootstrap.sys, "stdin", self.payload()), \
                        patch.object(bootstrap, "logger") as logger:
                    self.assertEqual(bootstrap.main(), 1)
                    logger.info.assert_not_called()
                    logger.error.assert_called_once()
                self.assertEqual(database, {})
                self.assertEqual(conn.pending, {})
                self.assertEqual(conn.depth, 0)
                self.assertLess(conn.events.index("rollback"), conn.events.index("close"))


if __name__ == "__main__":
    unittest.main()
