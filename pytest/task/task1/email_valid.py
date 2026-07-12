import re

def is_valid_email(email:str)->bool:
    pattern=r"^[A-ZAa-z0-9_+]+(\.[a-zA-Z0-9_+]+)*@[A-Za-z0-9-]+(\.[A-za-z0-9-]+)*\.[A-Za-z]{2,6}$"
    return re.fullmatch(pattern,email)

def test_email_invalid():
    assert not is_valid_email("user..name@gmail.com")
    assert not is_valid_email("user@domain")
    assert not is_valid_email("@domain.com")