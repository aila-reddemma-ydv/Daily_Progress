import re

def extract_urls(text: str) -> list:

    pattern = r"(?:https?://|www\.)\S+"

    matches = re.findall(pattern, text)

    result = []

    for url in matches:
        result.append(url.rstrip(".,!"))

    return result