import importlib
import os
import struct
import subprocess
import sys
import unittest
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "web"))
os.environ.pop("APPLICATIONINSIGHTS_CONNECTION_STRING", None)
import app
import bootstrap


class ConnectionTests(unittest.TestCase):
    def setUp(self):
        self.environment = patch.dict(os.environ, {
            "SQL_SERVER": "example.database.windows.net",
            "SQL_DATABASE": "sample}db",
        }, clear=True)
        self.environment.start()
        self.addCleanup(self.environment.stop)
        app.get_credential.cache_clear()
        self.addCleanup(app.get_credential.cache_clear)

    @patch.object(app.pyodbc, "connect")
    @patch.object(app.pyodbc, "drivers", return_value=["ODBC Driver 18 for SQL Server"])
    @patch.object(app, "get_credential")
    def test_passwordless_connection_escapes_values_and_refreshes_token(self, credential, drivers, connect):
        credential.return_value.get_token.return_value.token = "test-token"
        app.get_db_connection()
        app.get_db_connection()
        args, kwargs = connect.call_args
        self.assertIn("DATABASE={sample}}db}", args[0])
        self.assertIn("Encrypt=yes;TrustServerCertificate=no", args[0])
        self.assertNotIn("PWD=", args[0])
        encoded = "test-token".encode("utf-16-le")
        self.assertEqual(kwargs["attrs_before"][1256], struct.pack("<I", len(encoded)) + encoded)
        self.assertEqual(credential.return_value.get_token.call_count, 2)

    @patch.object(app.pyodbc, "drivers", return_value=[])
    def test_driver_missing_fails_before_credentials(self, drivers):
        with patch.object(app, "get_credential") as credential:
            with self.assertRaisesRegex(RuntimeError, "ODBC Driver 18"):
                app.get_db_connection()
            credential.assert_not_called()

    def test_missing_settings(self):
        os.environ.pop("SQL_SERVER")
        with self.assertRaisesRegex(ValueError, "SQL_SERVER"):
            app.get_db_connection()

    @patch.object(app, "ManagedIdentityCredential")
    @patch.object(app, "AzureCliCredential")
    def test_explicit_identity_in_azure_cli_locally(self, cli, managed):
        self.assertIs(app.get_credential(), cli.return_value)
        app.get_credential.cache_clear()
        with patch.dict(os.environ, {"AZURE_CLIENT_ID": "test-client"}):
            self.assertIs(app.get_credential(), managed.return_value)
        managed.assert_called_once_with(client_id="test-client")

    def test_new_distro_configures_only_the_named_application_logger(self):
        with patch("microsoft.opentelemetry.use_microsoft_opentelemetry") as configure:
            with patch.dict(os.environ, {"APPLICATIONINSIGHTS_CONNECTION_STRING": "test-only"}):
                importlib.reload(app)
            configure.assert_called_once_with(
                enable_azure_monitor=True, logger_name="database_app",
            )
        importlib.reload(app)

    def test_telemetry_initializes_before_flask_is_imported_in_fresh_process(self):
        script = """
import os, sys, types
sys.path.insert(0, sys.argv[1])
telemetry = types.ModuleType("microsoft.opentelemetry")
def configure(**kwargs):
    assert "flask" not in sys.modules
telemetry.use_microsoft_opentelemetry = configure
sys.modules["microsoft.opentelemetry"] = telemetry
os.environ["APPLICATIONINSIGHTS_CONNECTION_STRING"] = "test-only"
import app
assert "flask" in sys.modules
"""
        result = subprocess.run(
            [sys.executable, "-B", "-c", script, str(Path(app.__file__).parent)],
            text=True, capture_output=True, timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.connection = MagicMock()
        self.cursor = self.connection.cursor.return_value
        self.patch = patch.object(app, "get_db_connection", return_value=self.connection)
        self.patch.start()
        self.addCleanup(self.patch.stop)
        self.client = app.app.test_client()

    def test_home_does_not_need_database(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        self.connection.cursor.assert_not_called()

    def test_products_preserve_zero_null_and_datetime(self):
        self.cursor.fetchall.return_value = [
            (1, "Free", None, Decimal("0"), datetime(2026, 1, 1)),
            (2, "Unpriced", "", None, None),
        ]
        response = self.client.get("/products")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json[0]["price"], 0.0)
        self.assertEqual(response.json[0]["created_at"], "2026-01-01T00:00:00")
        self.assertIsNone(response.json[1]["price"])
        self.assertIsNone(response.json[1]["created_at"])
        self.cursor.close.assert_called_once()
        self.connection.close.assert_called_once()

    def test_product_lookup_is_parameterized_and_missing_is_404(self):
        self.cursor.fetchone.return_value = (7, "Product", None, Decimal("1.50"), None)
        self.assertEqual(self.client.get("/products/7").json["id"], 7)
        self.assertEqual(self.cursor.execute.call_args.args[1], (7,))
        self.assertIn("WHERE id = ?", self.cursor.execute.call_args.args[0])
        self.cursor.fetchone.return_value = None
        self.assertEqual(self.client.get("/products/999").status_code, 404)
        self.assertEqual(self.client.get("/products/not-a-number").status_code, 404)

    def test_health_checks_read_permission_and_schema(self):
        self.cursor.fetchone.return_value = None
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertIn("dbo.products", self.cursor.execute.call_args.args[0])

    def test_query_failures_close_resources_without_leaking_details(self):
        self.cursor.execute.side_effect = RuntimeError("sensitive-test-detail")
        for path, status in (("/products", 500), ("/products/1", 500), ("/health", 503)):
            with self.subTest(path=path), self.assertLogs(app.LOGGER_NAME) as logs:
                response = self.client.get(path)
                self.assertEqual(response.status_code, status)
                self.assertNotIn("sensitive-test-detail", response.get_data(as_text=True))
                self.assertNotIn("sensitive-test-detail", " ".join(logs.output))
        self.assertEqual(self.connection.close.call_count, 3)
        self.assertEqual(self.cursor.close.call_count, 3)

    def test_connect_failure_is_unhealthy(self):
        with patch.object(app, "get_db_connection", side_effect=RuntimeError("test-only-detail")):
            with self.assertLogs(app.LOGGER_NAME):
                self.assertEqual(self.client.get("/health").status_code, 503)

    def test_runtime_sql_errors_log_only_state_and_native_codes(self):
        self.cursor.execute.side_effect = app.pyodbc.Error(
            "42000", "[SQL Server]sensitive-test-detail (40615) (SQLExecDirectW)",
        )
        for path, status in (("/products", 500), ("/products/1", 500), ("/health", 503)):
            with self.subTest(path=path), self.assertLogs(app.LOGGER_NAME) as logs:
                response = self.client.get(path)
                self.assertEqual(response.status_code, status)
                self.assertIn("SQLSTATE=42000; SQLCODES=40615", " ".join(logs.output))
                self.assertNotIn("sensitive-test-detail", " ".join(logs.output))
                self.assertNotIn("SQLSTATE", response.get_data(as_text=True))


class BootstrapTests(unittest.TestCase):
    def setUp(self):
        self.connection = MagicMock()
        self.cursor = self.connection.cursor.return_value

    def test_seed_empty_database_and_skip_existing_rows(self):
        self.cursor.fetchone.side_effect = [(0,), (5,)]
        app.init_database(self.connection)
        app.init_database(self.connection)
        self.cursor.executemany.assert_called_once()
        self.assertEqual(len(self.cursor.executemany.call_args.args[1]), 5)
        self.assertIn("sp_getapplock", self.cursor.execute.call_args_list[0].args[0])
        self.assertEqual(self.cursor.close.call_count, 2)

    @patch.object(bootstrap, "get_db_connection")
    def test_bootstrap_grants_only_table_read_and_commits(self, connect):
        connect.return_value = self.connection
        self.cursor.fetchone.return_value = (5,)
        bootstrap.bootstrap("test-token", "00112233-4455-6677-8899-aabbccddeeff")
        statements = " ".join(call.args[0] for call in self.cursor.execute.call_args_list)
        self.assertIn("GRANT SELECT ON OBJECT::dbo.products", statements)
        self.assertNotIn("db_owner", statements)
        self.assertIn("TYPE = E", statements)
        self.assertIn("SID = 0x33221100554477668899aabbccddeeff", statements)
        self.connection.commit.assert_called_once()
        self.connection.close.assert_called_once()

    @patch.object(bootstrap, "get_db_connection")
    def test_bootstrap_failure_rolls_back_and_closes(self, connect):
        connect.return_value = self.connection
        self.cursor.executemany.side_effect = RuntimeError("seed failed")
        self.cursor.fetchone.return_value = (0,)
        with self.assertRaisesRegex(RuntimeError, "seed failed"):
            bootstrap.bootstrap("test-token", "00000000-0000-0000-0000-000000000001")
        self.connection.rollback.assert_called_once()
        self.connection.commit.assert_not_called()
        self.connection.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
