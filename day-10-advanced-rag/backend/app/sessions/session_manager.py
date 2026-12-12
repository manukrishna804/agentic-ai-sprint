import time
import uuid
from threading import RLock

# Session expires after 30 minutes of inactivity.
SESSION_TTL_SECONDS = 30 * 60

_sessions = {}
_lock = RLock()


def create_session():
    """Create a new isolated user session."""

    session_id = str(uuid.uuid4())

    with _lock:
        _sessions[session_id] = {
            "document_id": None,
            "filename": None,
            "chat_history": [],
            "created_at": time.time(),
            "last_activity": time.time()
        }

    return session_id


def get_session(session_id: str):
    """Retrieve a valid session and update its activity."""

    with _lock:
        session = _sessions.get(session_id)

        if not session:
            return None

        if time.time() - session["last_activity"] > SESSION_TTL_SECONDS:
            return None

        session["last_activity"] = time.time()

        return session


def update_session(session_id: str, **kwargs):
    """Update session information."""

    with _lock:
        session = get_session(session_id)

        if session is None:
            return False

        session.update(kwargs)

        return True


def add_chat_message(session_id: str, role: str, content: str):
    """Store conversation history in memory."""

    with _lock:
        session = get_session(session_id)

        if session is None:
            return False

        session["chat_history"].append({
            "role": role,
            "content": content,
            "timestamp": time.time()
        })

        return True


def delete_session(session_id: str):
    """Remove session data from memory."""

    with _lock:
        session = _sessions.pop(session_id, None)

    if session:
        document_id = session.get("document_id")

        if document_id:
            from app.retrieval.vector_store import delete_document
            delete_document(document_id)

        return True

    return False


def cleanup_expired_sessions():
    """Remove expired sessions and associated document data."""

    now = time.time()

    with _lock:
        expired_ids = [
            session_id
            for session_id, session in _sessions.items()
            if now - session["last_activity"] > SESSION_TTL_SECONDS
        ]

    for session_id in expired_ids:
        delete_session(session_id)

    return len(expired_ids)