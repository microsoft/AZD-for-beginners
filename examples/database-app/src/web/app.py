import logging
import os
import struct
from contextlib import closing
from functools import lru_cache

from sql_errors import sql_error_summary

import pyodbc
from azure.identity import AzureCliCredential, ManagedIdentityCredential

LOGGER_NAME = "database_app"
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(LOGGER_NAME)
logging.getLogger("azure.identity").setLevel(logging.CRITICAL)
pyodbc.pooling = False

if os.getenv("APPLICATIONINSIGHTS_CONNECTION_STRING"):
    from microsoft.opentelemetry import use_microsoft_opentelemetry

    use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=LOGGER_NAME)

from flask import Flask, jsonify

app = Flask(__name__)
SQL_ACCESS_TOKEN = 1256
PRODUCT_COLUMNS = "id, name, description, price, created_at"


@lru_cache(maxsize=1)
def get_credential():
    client_id = os.getenv("AZURE_CLIENT_ID")
    if client_id:
        return ManagedIdentityCredential(client_id=client_id)
    return AzureCliCredential()


def get_db_connection(access_token=None):
    """Use an Entra token, never a SQL username/password or a cached SQL token."""
    server = os.environ.get("SQL_SERVER")
    database = os.environ.get("SQL_DATABASE")
    if not server or not database:
        raise ValueError("Set SQL_SERVER and SQL_DATABASE before connecting")
    if "ODBC Driver 18 for SQL Server" not in pyodbc.drivers():
        raise RuntimeError("Install Microsoft ODBC Driver 18 for SQL Server")

    def quote(value):
        return "{" + value.replace("}", "}}") + "}"

    connection_string = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={quote('tcp:' + server + ',1433')};DATABASE={quote(database)};"
        "Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;"
    )
    if access_token is None:
        access_token = get_credential().get_token("https://database.windows.net/.default").token
    encoded = access_token.encode("utf-16-le")
    token_struct = struct.pack("<I", len(encoded)) + encoded
    return pyodbc.connect(
        connection_string, attrs_before={SQL_ACCESS_TOKEN: token_struct}, autocommit=False,
    )


def init_database(conn):
    """Run only as the deployment administrator, inside the bootstrap transaction."""
    with closing(conn.cursor()) as cursor:
        # Serialize provisioning runs before checking the schema or seeding rows.
        cursor.execute("""
            SET XACT_ABORT ON;
            DECLARE @result int;
            EXEC @result = sys.sp_getapplock
                @Resource = 'database-app-bootstrap', @LockMode = 'Exclusive',
                @LockOwner = 'Transaction', @LockTimeout = 60000;
            IF @result < 0 THROW 51000, 'Could not acquire bootstrap lock', 1;
            IF OBJECT_ID(N'dbo.products', N'U') IS NULL
            CREATE TABLE dbo.products (
                id INT PRIMARY KEY IDENTITY(1,1),
                name NVARCHAR(100) NOT NULL,
                description NVARCHAR(500),
                price DECIMAL(10, 2),
                created_at DATETIME2 DEFAULT SYSUTCDATETIME()
            );
        """)
        cursor.execute("SELECT COUNT(*) FROM dbo.products")
        if cursor.fetchone()[0] == 0:
            cursor.executemany(
                "INSERT INTO dbo.products (name, description, price) VALUES (?, ?, ?)",
                [
                    ("Laptop", "High-performance laptop", "1299.99"),
                    ("Mouse", "Wireless ergonomic mouse", "29.99"),
                    ("Keyboard", "Mechanical keyboard", "89.99"),
                    ("Monitor", "27-inch 4K monitor", "399.99"),
                    ("Webcam", "HD webcam with microphone", "79.99"),
                ],
            )


def serialize_product(row):
    return {
        "id": row[0],
        "name": row[1],
        "description": row[2],
        "price": float(row[3]) if row[3] is not None else None,
        "created_at": row[4].isoformat() if row[4] else None,
    }


@app.get("/")
def home():
    return jsonify({
        "message": "Welcome to the Database App API",
        "endpoints": {
            "/": "This help message",
            "/health": "Database readiness check",
            "/products": "List all products",
            "/products/<id>": "Get product by ID",
        },
    })


@app.get("/health")
def health():
    try:
        with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
            cursor.execute("SELECT TOP (1) id FROM dbo.products")
            cursor.fetchone()
        return jsonify({"status": "healthy", "database": "connected"}), 200
    except Exception as error:
        # Driver/credential exception messages can contain connection/account details.
        logger.error("Database readiness check failed; %s", sql_error_summary(error))
        return jsonify({"status": "unhealthy", "database": "disconnected"}), 503


@app.get("/products")
def get_products():
    try:
        with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
            cursor.execute(f"SELECT {PRODUCT_COLUMNS} FROM dbo.products ORDER BY id")
            products = [serialize_product(row) for row in cursor.fetchall()]
        logger.info("Retrieved products")
        return jsonify(products), 200
    except Exception as error:
        logger.error("Product list query failed; %s", sql_error_summary(error))
        return jsonify({"error": "An internal error has occurred"}), 500


@app.get("/products/<int:product_id>")
def get_product(product_id):
    try:
        with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
            cursor.execute(
                f"SELECT {PRODUCT_COLUMNS} FROM dbo.products WHERE id = ?",
                (product_id,),
            )
            row = cursor.fetchone()
        if row is None:
            return jsonify({"error": "Product not found"}), 404
        return jsonify(serialize_product(row)), 200
    except Exception as error:
        logger.error("Product lookup query failed; %s", sql_error_summary(error))
        return jsonify({"error": "An internal error has occurred"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
