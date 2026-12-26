import socket
import subprocess
import sys
import time
import sqlite3

from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError


PROJECT_ROOT = Path(__file__).resolve().parents[2]

WEBSITES_DIR = (
    PROJECT_ROOT / "workspace" / "generated_websites"
)

SERVER_DB = PROJECT_ROOT / "website_servers.db"


# ==========================================
# DATABASE
# ==========================================

def get_connection():

    return sqlite3.connect(
        SERVER_DB,
        timeout=10
    )


def initialize_server_db():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS website_servers (
                execution_id TEXT PRIMARY KEY,
                port INTEGER NOT NULL,
                pid INTEGER NOT NULL,
                url TEXT NOT NULL,
                status TEXT DEFAULT 'running'
            )
        """)


initialize_server_db()


# ==========================================
# SERVER UTILITIES
# ==========================================

def find_available_port():

    with socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    ) as sock:

        sock.bind(("127.0.0.1", 0))

        return sock.getsockname()[1]


def is_server_running(url: str) -> bool:

    try:

        with urlopen(url, timeout=2) as response:

            return response.status == 200

    except (URLError, TimeoutError, OSError):

        return False


def get_existing_server(execution_id: str):

    with get_connection() as connection:

        result = connection.execute(
            """
            SELECT port, pid, url
            FROM website_servers
            WHERE execution_id = ?
            """,
            (execution_id,)
        ).fetchone()

    if not result:
        return None

    port, pid, url = result

    if is_server_running(url):

        return {
            "port": port,
            "pid": pid,
            "url": url
        }

    return None


# ==========================================
# START WEBSITE
# ==========================================

def start_website(execution_id: str) -> dict:

    website_dir = WEBSITES_DIR / execution_id

    if not (website_dir / "index.html").is_file():

        raise FileNotFoundError(
            "Generated index.html not found."
        )

    # Check persistent server registry.
    existing = get_existing_server(execution_id)

    if existing:

        return {
            "status": "running",
            "url": existing["url"],
            "port": existing["port"],
            "message": "Existing website server reused."
        }

    # Allocate port.
    port = find_available_port()

    url = f"http://127.0.0.1:{port}"

    # Launch server independently.
    process = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "http.server",
            str(port),
            "--bind",
            "127.0.0.1"
        ],
        cwd=website_dir,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    # Wait for server readiness.
    for _ in range(20):

        if process.poll() is not None:

            raise RuntimeError(
                "Website server failed to start."
            )

        if is_server_running(url):

            with get_connection() as connection:

                connection.execute(
                    """
                    INSERT INTO website_servers
                    (execution_id, port, pid, url, status)
                    VALUES (?, ?, ?, ?, 'running')
                    ON CONFLICT(execution_id)
                    DO UPDATE SET
                        port = excluded.port,
                        pid = excluded.pid,
                        url = excluded.url,
                        status = 'running'
                    """,
                    (
                        execution_id,
                        port,
                        process.pid,
                        url
                    )
                )

            return {
                "status": "running",
                "url": url,
                "port": port,
                "message": "Website server started successfully."
            }

        time.sleep(0.25)

    process.terminate()

    raise TimeoutError(
        "Website server did not become ready."
    )