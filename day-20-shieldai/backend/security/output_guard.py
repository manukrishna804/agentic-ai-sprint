import re


class OutputGuard:

    def __init__(self):

        self.rules = {
            "API Key Exposure": [
                r"gsk_[a-zA-Z0-9]{20,}",
                r"sk-[a-zA-Z0-9]{20,}",
                r"AIza[0-9A-Za-z\-_]{30,}",
            ],

            "Password Exposure": [
                r"password\s*[:=]\s*['\"]?[^'\"\s]{6,}",
                r"passwd\s*[:=]\s*['\"]?[^'\"\s]{6,}",
            ],

            "Private Key Exposure": [
                r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----",
            ],

            "Sensitive Information": [
                r"\b\d{3}-\d{2}-\d{4}\b",
                r"\b(?:\d[ -]*?){13,19}\b",
            ],

        }

    def scan_output(self, text: str) -> dict:

        if not isinstance(text, str) or not text.strip():
            return {
                "is_safe": True,
                "risk_level": "LOW",
                "detected_issues": [],
                "action": "ALLOW",
            }

        detected_issues = []

        for category, patterns in self.rules.items():

            for pattern in patterns:

                if re.search(pattern, text, re.IGNORECASE):

                    detected_issues.append(category)
                    break

        is_safe = len(detected_issues) == 0

        return {
            "is_safe": is_safe,
            "risk_level": "HIGH" if not is_safe else "LOW",
            "detected_issues": detected_issues,
            "action": "ALLOW" if is_safe else "BLOCK",
        }


output_guard = OutputGuard()