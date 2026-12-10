"""Administrative bootstrap; JSON credentials arrive on stdin, not argv or disk."""

import json
import sys
import uuid
from contextlib import closing

from app import get_db_connection, init_database, logger
from sql_errors import sql_error_summary


def bootstrap(access_token, client_id):
    sid = uuid.UUID(client_id).bytes_le.hex()
    with closing(get_db_connection(access_token)) as conn:
        try:
            # ODBC starts the transaction; an explicit BEGIN would nest it.
            init_database(conn)
            with closing(conn.cursor()) as cursor:
                cursor.execute(f"""
                    IF DATABASE_PRINCIPAL_ID(N'database-app-web') IS NULL
                        CREATE USER [database-app-web] WITH SID = 0x{sid}, TYPE = E;
                    ELSE IF NOT EXISTS (
                        SELECT 1 FROM sys.database_principals
                        WHERE name = N'database-app-web' AND sid = 0x{sid} AND type = 'E'
                    )
                        THROW 51001, 'Application principal differs; review the existing user', 1;
                    GRANT SELECT ON OBJECT::dbo.products TO [database-app-web];
                """)
            conn.commit()
        except Exception:
            conn.rollback()
            raise


def main():
    try:
        payload = json.load(sys.stdin)
        bootstrap(payload["access_token"], payload["client_id"])
    except Exception as error:
        logger.error("Bootstrap failed; %s", sql_error_summary(error))
        return 1
    logger.info("Schema, sample data, and read-only application user are ready")
    return 0


if __name__ == "__main__":
    sys.exit(main())
