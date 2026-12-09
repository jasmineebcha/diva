"""
DIVA: Digital Inclusion & Visibility Assessment
Database connection and initialization module.
"""

import sqlite3
from pathlib import Path


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DATABASE_PATH = DATA_DIR / "diva.db"
SCHEMA_PATH = DATA_DIR / "schema.sql"


def get_connection(db_path=DATABASE_PATH):
    """Create a database connection with foreign keys enabled."""

    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database(db_path=DATABASE_PATH):
    """Initialize the database using the SQL schema."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    connection = get_connection(db_path)

    try:
        schema = SCHEMA_PATH.read_text(encoding="utf-8")
        connection.executescript(schema)
        connection.commit()

    finally:
        connection.close()


def verify_database(db_path=DATABASE_PATH):
    """Return the names of the database tables."""

    connection = get_connection(db_path)

    try:
        tables = connection.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = ?
            ORDER BY name
            """,
            ("table",)
        ).fetchall()

        return [table["name"] for table in tables]

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()

    print("DIVA database initialized successfully.")
    print(f"Database location: {DATABASE_PATH}")
    print("\nDatabase tables:")

    for table in verify_database():
        print(f"  - {table}")
