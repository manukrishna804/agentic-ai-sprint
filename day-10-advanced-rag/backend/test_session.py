from app.sessions.session_manager import (
    create_session,
    get_session,
    add_chat_message,
    delete_session
)


# Create session
session_id = create_session()

print("Session created:", session_id)


# Retrieve session
session = get_session(session_id)

print("Session retrieved:", session is not None)


# Add chat message
add_chat_message(
    session_id,
    "user",
    "What is this document about?"
)


# Check chat history
session = get_session(session_id)

print("Chat history:", session["chat_history"])


# Delete session
deleted = delete_session(session_id)

print("Session deleted:", deleted)


# Verify deletion
print("Session after deletion:", get_session(session_id))