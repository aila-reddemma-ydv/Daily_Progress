from date_valid import extract_dates
import pytest 

def test_dates():

    text = "Dates: 12/05/2023 and 2024-01-15"

    assert extract_dates(text) == [
        "2023-05-12",
        "2024-01-15"
    ]