import os
import json

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def extract_knowledge(text):

    prompt = f"""
You are an expert knowledge graph information extraction system.

Extract entities and their precise relationships from the text.

IMPORTANT RULES:

1. Extract all important entities.
2. Identify the exact relationship expressed in the text.
3. Do not replace specific relationships with generic relationships.
4. Use meaningful relationship names such as:
   - FOUNDED
   - DEVELOPED
   - USES
   - WORKS_ON
   - HEADQUARTERED_IN
   - EMPLOYS
   - CREATED
   - OWNS
5. Preserve the original meaning.
6. Do not invent information.
7. Return valid JSON only.

Expected JSON format:

{{
    "entities": [
        {{"name": "Elon Musk", "type": "Person"}},
        {{"name": "SpaceX", "type": "Organization"}}
    ],
    "relationships": [
        {{
            "source": "Elon Musk",
            "relation": "FOUNDED",
            "target": "SpaceX"
        }}
    ]
}}

Text:
{text}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        response_format={"type": "json_object"}
    )

    result = response.choices[0].message.content

    return json.loads(result)


if __name__ == "__main__":

    sample_text = """
    Manu is an AI Engineer working on Project Alpha.

    Project Alpha uses Python and LangGraph.

    Anu is a Backend Engineer working on Project Beta.

    Project Beta uses Python and FastAPI.
    """

    knowledge = extract_knowledge(sample_text)

    print("\nEXTRACTED ENTITIES:")
    print(json.dumps(
        knowledge["entities"],
        indent=4
    ))

    print("\nEXTRACTED RELATIONSHIPS:")
    print(json.dumps(
        knowledge["relationships"],
        indent=4
    ))