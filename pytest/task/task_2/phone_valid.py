import re

'''The ?: tells Python:

"Group these characters together, but don't create a capturing group."

Example:

(cat|dog)

This captures either cat or dog.

(?:cat|dog)

This still matches cat or dog, but it doesn't create a group.

Why use (?:...)?

Suppose we want to match an optional country code.'''
def extract_indian_numbers(text: str) -> list:
    pattern=r"^(?:\+91-|91\s)?[6-9]\d{9}$"
    return re.findall(pattern,text)