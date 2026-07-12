from credit import mask_card
import pytest

def test_mask_card():

    assert mask_card("1234567812345678") == "************5678"