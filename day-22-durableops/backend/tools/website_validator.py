from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse


PROJECT_ROOT = Path(__file__).resolve().parents[2]

WEBSITES_DIR = (
    PROJECT_ROOT / "workspace" / "generated_websites"
)


class WebsiteParser(HTMLParser):

    def __init__(self):

        super().__init__()

        self.css_linked = False
        self.js_linked = False

        self.errors = []

    def handle_starttag(self, tag, attrs):

        attrs = dict(attrs)

        if tag == "link":

            href = attrs.get("href", "")

            parsed = urlparse(href)

            filename = Path(parsed.path).name.lower()

            if filename == "style.css":
                self.css_linked = True

        if tag == "script":

            src = attrs.get("src", "")

            parsed = urlparse(src)

            filename = Path(parsed.path).name.lower()

            if filename == "script.js":
                self.js_linked = True


def validate_website(execution_id: str) -> dict:

    website_dir = WEBSITES_DIR / execution_id

    if not website_dir.is_dir():

        raise FileNotFoundError(
            "Generated website directory not found."
        )

    required_files = [
        "index.html",
        "style.css",
        "script.js"
    ]

    missing_files = []

    for filename in required_files:

        file_path = website_dir / filename

        if not file_path.is_file():
            missing_files.append(filename)

        elif file_path.stat().st_size == 0:
            missing_files.append(f"{filename} (empty)")

    if missing_files:

        raise FileNotFoundError(
            f"Missing or empty files: {missing_files}"
        )

    html_content = (
        website_dir / "index.html"
    ).read_text(encoding="utf-8")

    parser = WebsiteParser()

    parser.feed(html_content)
    parser.close()

    if not parser.css_linked:

        raise ValueError(
            "CSS file is not linked in index.html."
        )

    if not parser.js_linked:

        raise ValueError(
            "JavaScript file is not linked in index.html."
        )

    return {

        "status": "validated",

        "website_path": str(website_dir),

        "validated_files": required_files,

        "checks": {
            "html_exists": True,
            "css_exists": True,
            "js_exists": True,
            "css_linked": True,
            "js_linked": True
        }
    }