import sqlite3
import os
from datetime import datetime, timezone


DB_PATH = "outputs/agent_cache.db"


def initialize_execution_history():

    os.makedirs("outputs", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS execution_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            question TEXT NOT NULL,

            model TEXT,

            complexity TEXT,

            cache_status TEXT,

            input_tokens INTEGER DEFAULT 0,

            output_tokens INTEGER DEFAULT 0,

            latency REAL,

            execution_time TEXT
        )
    """)

    conn.commit()
    conn.close()

    print("Execution history database initialized!")


def save_execution(
    question,
    model,
    complexity,
    cache_status,
    input_tokens,
    output_tokens,
    latency
):

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        INSERT INTO execution_history (
            question,
            model,
            complexity,
            cache_status,
            input_tokens,
            output_tokens,
            latency,
            execution_time
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        question,
        model,
        complexity,
        cache_status,
        input_tokens,
        output_tokens,
        latency,
        datetime.now(timezone.utc).isoformat()
    ))

    conn.commit()
    conn.close()


def get_execution_history():

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    rows = conn.execute("""
        SELECT * FROM execution_history
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return [dict(row) for row in rows]


if __name__ == "__main__":

    initialize_execution_history()

    print("Execution tracker setup completed!")