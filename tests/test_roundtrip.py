"""Write a number as words, read it back as a number: the same number.

This is the property the two halves exist for - what a person said is what
gets written down, and what gets written down is what a person would say.
"""

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from arabic_numbers import to_digits, to_words


def test_every_number_under_a_thousand_round_trips():
    for n in range(1000):
        assert to_digits(to_words(n) + " جنيه") == f"{n} جنيه"


def test_a_thousand_numbers_across_the_range_round_trip():
    for n in range(1000, 1_000_000, 997):
        assert to_digits(to_words(n) + " جنيه") == f"{n} جنيه"


@settings(max_examples=400, deadline=None)
@given(st.integers(min_value=0, max_value=999_999))
def test_any_number_round_trips(n):
    assert to_digits(to_words(n) + " جنيه") == f"{n} جنيه"


@pytest.mark.parametrize("n", [100, 1000, 100000, 2000, 1500])
def test_the_currency_word_is_what_makes_a_bare_hundred_a_number(n):
    """«مية» on its own is water; «مية جنيه» is a hundred. Every other number
    under a thousand needs no context."""
    assert to_digits(to_words(n) + " جنيه") == f"{n} جنيه"
