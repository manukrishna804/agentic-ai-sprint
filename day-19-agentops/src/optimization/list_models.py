import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def list_available_models():

    models = client.models.list()

    print("\n========== AVAILABLE GROQ MODELS ==========")

    for model in models.data:
        print(model.id)


if __name__ == "__main__":
    list_available_models()