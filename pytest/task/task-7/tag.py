import re

def extract_tags(html: str) -> list:

    pattern = r"<([A-Za-z][A-Za-z0-9]*)>"

    return re.findall(pattern, html)