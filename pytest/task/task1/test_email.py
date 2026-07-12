from email_valid import is_valid_email
import pytest

def test_email_valid():
    assert is_valid_email("ailareddemma@gamil.com")
    assert is_valid_email("test_user@domain.co.in")
