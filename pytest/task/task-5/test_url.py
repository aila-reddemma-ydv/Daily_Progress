from url_valid import extract_urls
import pytest

def test_urls():
    text = "Visit https://google.com, www.example.org!"
    assert extract_urls(text) == [
        "https://google.com",
        "www.example.org"
    ]