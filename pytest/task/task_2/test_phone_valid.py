from phone_valid import extract_indian_numbers
import pytest

def test_indian_numbers():
    text = "Call +91-9876543210 or 9123456789 or 1234567890"
    print(extract_indian_numbers(text))