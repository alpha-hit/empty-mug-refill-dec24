"""Tests for the Empty Mug refill text entry."""
from main import ENTRY


def test_under_159_chars():
    assert len(ENTRY) < 159, f"entry is {len(ENTRY)} chars, must be < 159"


def test_one_line():
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    assert ENTRY


def test_mentions_3pm_and_refill():
    assert "3:00 PM" in ENTRY
    assert "Refill" in ENTRY


if __name__ == "__main__":
    test_under_159_chars()
    test_one_line()
    test_mentions_3pm_and_refill()
    print(f"OK: {len(ENTRY)} chars, one line")
