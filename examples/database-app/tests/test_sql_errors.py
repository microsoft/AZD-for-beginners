import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "web"))
from sql_errors import extract_sql_error_summary, sql_error_summary


class SqlErrorTests(unittest.TestCase):
    def test_driver_details_are_replaced_with_state_and_deduplicated_codes(self):
        error = Exception(
            "42000",
            "[SQL Server]sensitive-test-host identity token (40615) (SQLDriverConnect);"
            "[SQL Server]sensitive-test-address (40615)",
        )
        self.assertEqual(sql_error_summary(error), "SQLSTATE=42000; SQLCODES=40615")

    def test_multiple_native_codes_include_signed_odbc_codes(self):
        error = Exception("08001", "redacted (-2146893019);redacted (4060) (SQLDriverConnect)")
        self.assertEqual(
            sql_error_summary(error), "SQLSTATE=08001; SQLCODES=-2146893019,4060",
        )

    def test_non_sql_failures_never_echo_messages_or_parenthesized_values(self):
        for args in ((), ("sensitive-test-detail (12345)",), ("42000\nsensitive", "(40615)")):
            with self.subTest(args=args):
                self.assertEqual(sql_error_summary(Exception(*args)), "SQLSTATE=unknown; SQLCODES=none")

    def test_hook_extracts_only_the_validated_summary(self):
        stderr = "private-test-detail\nERROR: SQLSTATE=42000; SQLCODES=40615\nprivate-test-detail"
        self.assertEqual(extract_sql_error_summary(stderr), "SQLSTATE=42000; SQLCODES=40615")

    def test_hook_rejects_appended_text_and_unbounded_numeric_values(self):
        self.assertEqual(extract_sql_error_summary("SQLSTATE=42000; SQLCODES=40615 private"), "")
        self.assertEqual(extract_sql_error_summary("SQLSTATE=42000; SQLCODES=999999999999"), "")
        self.assertEqual(sql_error_summary(Exception("42000", "redacted (9999999999)")),
                         "SQLSTATE=42000; SQLCODES=none")


if __name__ == "__main__":
    unittest.main()
