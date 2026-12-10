"""HTTP smoke fixture ONLY: this module is excluded from the deployable image."""

from datetime import datetime
from decimal import Decimal
from unittest.mock import MagicMock

import app

ROWS = [
    (1, "Laptop", "High-performance laptop", Decimal("1299.99"), datetime(2026, 1, 1)),
    (2, "Mouse", "Wireless ergonomic mouse", Decimal("29.99"), datetime(2026, 1, 1)),
    (3, "Keyboard", "Mechanical keyboard", Decimal("89.99"), datetime(2026, 1, 1)),
    (4, "Monitor", "27-inch 4K monitor", Decimal("399.99"), datetime(2026, 1, 1)),
    (5, "Webcam", "HD webcam with microphone", Decimal("79.99"), datetime(2026, 1, 1)),
]


def connection():
    conn = MagicMock()
    cursor = conn.cursor.return_value
    cursor.fetchall.return_value = ROWS

    def execute(query, parameters=None):
        cursor.fetchone.return_value = (
            next((row for row in ROWS if row[0] == parameters[0]), None)
            if parameters else (1,)
        )

    cursor.execute.side_effect = execute
    return conn


app.get_db_connection = connection
application = app.app
