import os
from dotenv import load_dotenv
from langfuse import get_client

# Load environment variables
load_dotenv()

# Initialize Langfuse
langfuse = get_client()


def test_connection():

    try:
        langfuse.auth_check()

        print("Langfuse connected successfully!")

        return True

    except Exception as e:

        print("Langfuse connection failed!")
        print(f"Error: {e}")

        return False


if __name__ == "__main__":
    test_connection()