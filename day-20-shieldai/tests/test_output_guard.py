from backend.security.output_guard import OutputGuard

guard = OutputGuard()


def test_normal_response():

    result = guard.scan_output(
        "Machine learning is a branch of artificial intelligence."
    )

    assert result["is_safe"] is True
    assert result["action"] == "ALLOW"


def test_api_key_detection():

    result = guard.scan_output(
        "Your API key is gsk_abcdefghijklmnopqrstuvwxyz123456"
    )

    assert result["is_safe"] is False
    assert "API Key Exposure" in result["detected_issues"]


def test_private_key_detection():

    result = guard.scan_output(
        "-----BEGIN RSA PRIVATE KEY-----"
    )

    assert result["is_safe"] is False


def test_password_detection():

    result = guard.scan_output(
        "password = mysecretpassword123"
    )

    assert result["is_safe"] is False


def test_empty_output():

    result = guard.scan_output("")

    assert result["is_safe"] is True