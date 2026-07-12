from line import parse_logs
import pytest

def test_logs():

    logs = "INFO 2024-01-01 User logged in"

    result = parse_logs(logs)

    assert result[0]["level"] == "INFO"