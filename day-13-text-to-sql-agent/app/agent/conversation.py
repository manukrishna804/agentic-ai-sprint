import streamlit as st
from datetime import datetime


def initialize_conversation():

    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = []


def add_to_history(question, sql_query, results):

    initialize_conversation()

    chat_entry = {
        "timestamp": datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        ),
        "question": question,
        "sql": sql_query,
        "results": results,
        "status": "Success"
    }

    st.session_state["chat_history"].append(chat_entry)


def clear_history():

    st.session_state["chat_history"] = []


def get_history():

    initialize_conversation()

    return st.session_state["chat_history"]