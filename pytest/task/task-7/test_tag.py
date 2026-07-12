from tag import extract_tags
import pytest

def test_tags():

    html = "<div><p>Hello</p></div>"

    assert extract_tags(html) == ["div", "p"]