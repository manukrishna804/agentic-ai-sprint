from urllib.parse import urlparse
import ipaddress
import socket


def validate_url(url: str) -> bool:
    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            return False

        hostname = parsed.hostname

        if not hostname:
            return False

        if hostname == "localhost":
            return False

        try:
            ip = ipaddress.ip_address(hostname)
            if not ip.is_global:
                return False
        except ValueError:
            # Resolve domain to check whether it points to a private IP.
            addresses = socket.getaddrinfo(
                hostname, None, type=socket.SOCK_STREAM
            )

            for address in addresses:
                ip = ipaddress.ip_address(address[4][0])
                if not ip.is_global:
                    return False

        return True

    except Exception:
        return False