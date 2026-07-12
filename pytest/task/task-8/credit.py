import re

def mask_card(text: str) -> str:

    digits = re.sub(r"\D", "", text)

    if len(digits) < 4:
        return text

    masked = "*" * (len(digits) - 4) + digits[-4:]

    if " " in text:

        groups = [masked[i:i+4] for i in range(0, len(masked), 4)]

        return " ".join(groups)

    return masked