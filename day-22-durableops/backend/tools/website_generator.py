import os
import json
import re
from pathlib import Path

from groq import Groq
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from the .env file.")

client = Groq(api_key=api_key)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

WEBSITES_DIR = (
    PROJECT_ROOT / "workspace" / "generated_websites"
)


def generate_website(prompt: str, execution_id: str) -> dict:
    """
    Generate a complete frontend website using Groq.

    Creates:
        index.html
        style.css
        script.js
    """

    if not prompt or not prompt.strip():
        raise ValueError("Website generation prompt cannot be empty.")

    if not re.fullmatch(r"[a-zA-Z0-9_-]{1,100}", execution_id):
        raise ValueError("Invalid execution ID.")

    website_dir = WEBSITES_DIR / execution_id

    website_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    system_prompt = """
You are an expert frontend developer.

Generate a complete, attractive and responsive website.

Technology requirements:
- HTML5
- CSS3
- Vanilla JavaScript

Return ONLY valid JSON using this exact structure:

{
    "html": "<complete HTML content>",
    "css": "<complete CSS content>",
    "js": "<complete JavaScript content>"
}

Website requirements:

1. Create a professional, modern and visually attractive design.
2. Make the website responsive for desktop, tablet and mobile.
3. Include appropriate sections based on the user's request.
4. Use semantic HTML5 elements.
5. Add smooth transitions and interactive elements where appropriate.
6. Link style.css from index.html.
7. Link script.js from index.html.
8. Ensure all three files work together.
9. Avoid unnecessary external dependencies.
10. Do not use Markdown code fences.
11. Do not include explanations outside the JSON object.
12. Escape characters correctly so the response is valid JSON.
"""

    response = client.chat.completions.create(

        model="openai/gpt-oss-120b",

        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.5,

        max_completion_tokens=12000,

        response_format={
            "type": "json_object"
        }
    )

    content = response.choices[0].message.content

    if not content or not content.strip():

        raise ValueError(
            "Groq returned an empty website response."
        )

    try:

        website = json.loads(content)

    except json.JSONDecodeError as error:

        print("\nInvalid JSON response from Groq:")
        print(content[:1000])

        raise ValueError(
            f"Could not parse generated website JSON: {error}"
        )

    # Validate generated response structure.
    for field in ["html", "css", "js"]:

        website[field] = (
        website[field]
        .replace("\\n", "\n")
        .replace("\\t", "\t")
        .replace("\\r", "\r")
        .replace('\\"', '"')
    )
    required_fields = ["html", "css", "js"]


    for field in required_fields:

        if field not in website:

            raise ValueError(
                f"Generated website is missing '{field}'."
            )

        if not isinstance(website[field], str):

            raise ValueError(
                f"Generated website field '{field}' must be a string."
            )

        if not website[field].strip():

            raise ValueError(
                f"Generated website field '{field}' is empty."
            )

    # Ensure the HTML references the generated assets.
    html_content = website["html"]

    if "style.css" not in html_content:

        raise ValueError(
            "Generated HTML does not reference style.css."
        )

    if "script.js" not in html_content:

        raise ValueError(
            "Generated HTML does not reference script.js."
        )

    # Write generated files.
    generated_files = {
        "index.html": website["html"],
        "style.css": website["css"],
        "script.js": website["js"]
    }

    for filename, content in generated_files.items():

        file_path = website_dir / filename

        file_path.write_text(
            content,
            encoding="utf-8"
        )

        print(f"Generated: {filename}")

    return {
        "website_path": str(website_dir),

        "files_created": list(
            generated_files.keys()
        ),

        "status": "generated"
    }