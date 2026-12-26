import sqlite3

from pathlib import Path


DB_PATH = Path(__file__).resolve().parents[2] / "workflow_control.db"


def get_connection():
    return sqlite3.connect(DB_PATH, timeout=10)


def initialize_control_db():

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS execution_controls (
                execution_id TEXT PRIMARY KEY,
                stop_requested INTEGER DEFAULT 0
            )
        """)


def request_stop(execution_id: str):

    with get_connection() as connection:
        connection.execute("""
            INSERT INTO execution_controls
                (execution_id, stop_requested)
            VALUES (?, 1)
            ON CONFLICT(execution_id)
            DO UPDATE SET stop_requested = 1
        """, (execution_id,))


def clear_stop_request(execution_id: str):

    with get_connection() as connection:
        connection.execute("""
            UPDATE execution_controls
            SET stop_requested = 0
            WHERE execution_id = ?
        """, (execution_id,))


def is_stop_requested(execution_id: str) -> bool:

    with get_connection() as connection:
        result = connection.execute("""
            SELECT stop_requested
            FROM execution_controls
            WHERE execution_id = ?
        """, (execution_id,)).fetchone()

    return bool(result and result[0])
if __name__ == "__main__":
    initialize_control_db()
    print("Workflow control database initialized!")