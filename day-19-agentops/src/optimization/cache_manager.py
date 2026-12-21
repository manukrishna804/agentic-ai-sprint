import sqlite3
import hashlib
import json
import os


DB_PATH = "outputs/agent_cache.db"


def initialize_cache():

    os.makedirs("outputs", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS response_cache (
            cache_key TEXT PRIMARY KEY,
            question TEXT,
            response TEXT
        )
    """)

    conn.commit()
    conn.close()


def generate_cache_key(question):

    return hashlib.sha256(
        question.strip().lower().encode()
    ).hexdigest()


def get_cached_response(question):

    conn = sqlite3.connect(DB_PATH)

    key = generate_cache_key(question)

    result = conn.execute(
        "SELECT response FROM response_cache WHERE cache_key = ?",
        (key,)
    ).fetchone()

    conn.close()

    if result:
        return json.loads(result[0])

    return None


def save_response(question, response):

    conn = sqlite3.connect(DB_PATH)

    key = generate_cache_key(question)

    conn.execute(
        """
        INSERT OR REPLACE INTO response_cache
        (cache_key, question, response)
        VALUES (?, ?, ?)
        """,
        (key, question, json.dumps(response))
    )

    conn.commit()
    conn.close()