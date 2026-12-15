import sqlite3
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Database location
DATABASE_PATH = BASE_DIR / "data" / "analyst.db"


def get_connection():
    """
    Establish connection with SQLite database.
    """

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    # Enable foreign key constraints
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """
    Initialize database.
    """

    connection = get_connection()

    try:
        connection.execute("SELECT 1")
        print("Database connected successfully!")

    finally:
        connection.close()
def get_readonly_connection():
    connection = sqlite3.connect(
        f"file:{DATABASE_PATH.as_posix()}?mode=ro",
        uri=True,
        timeout=10
    )
    connection.row_factory = sqlite3.Row
    return connection


if __name__ == "__main__":
    initialize_database()