import webbrowser
from urllib.parse import urlparse


def open_website(url: str) -> dict:
    """
    Open a locally hosted generated website
    in the default browser.
    """

    if not url:
        raise ValueError("Website URL is missing.")

    parsed_url = urlparse(url)

    if parsed_url.scheme != "http":
        raise ValueError("Only HTTP websites are supported.")

    if parsed_url.hostname not in (
        "127.0.0.1",
        "localhost"
    ):
        raise ValueError(
            "Only locally hosted websites can be opened."
        )

    if not parsed_url.port:
        raise ValueError("Website URL does not contain a valid port.")

    opened = webbrowser.open(
        url,
        new=2,
        autoraise=True
    )

    if not opened:
        raise RuntimeError(
            "Could not open the website in the default browser."
        )

    return {
        "status": "opened",
        "url": url,
        "message": "Website opened in the default browser."
    }