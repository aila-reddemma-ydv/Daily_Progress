import re

def extract_dates(text: str) -> list:

    pattern = r"\d{2}/\d{2}/\d{4}|\d{4}-\d{2}-\d{2}"

    matches = re.findall(pattern, text)

    result = []

    for date in matches:

        if "/" in date:

            day, month, year = date.split("/")

            result.append(f"{year}-{month}-{day}")

        else:

            result.append(date)

    return result