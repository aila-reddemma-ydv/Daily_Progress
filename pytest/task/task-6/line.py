import re

def parse_logs(text: str) -> list:

    pattern = r"(INFO|ERROR|WARNING)\s+(\d{4}-\d{2}-\d{2})\s+(.*)"

    result = []

    for line in text.splitlines():

        match = re.match(pattern, line)

        if match:

            level, date, message = match.groups()

            result.append({
                "level": level,
                "date": date,
                "message": message
            })

    return result