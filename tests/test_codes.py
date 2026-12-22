"""A part number read aloud - digit by digit or in its printed groups."""

import pytest

from arabic_numbers import (codes_to_digits, is_number_word, said_digits,
                            spoken_codes, to_digits)

SAID_BY_DIGIT = "واحد واحد اربعة اتنين سبعة تسعة خمسة تلاتة واحد اتنين خمسة"
SAID_BY_GROUP = "حداشر اتنين واربعين سبعة تسعمية تلاتة وخمسين مية خمسة وعشرين"
CODE = "11427953125"


@pytest.mark.parametrize("said", [
    SAID_BY_DIGIT,
    SAID_BY_GROUP,
    "عندك حداشر اتنين و اربعين سبعة تسعمية وتلاتة وخمسين مية وخمسة وعشرين؟",
    "رقمها أحد عشر اثنان وأربعون سبعة تسعمائة ثلاثة وخمسون مائة خمسة وعشرون",
    "عايز اتنين، رقمها " + SAID_BY_DIGIT,
])
def test_digit_by_digit_and_in_groups(said):
    assert CODE in spoken_codes(said)


def test_a_pause_in_the_middle():
    said = "واحد واحد اربعة اتنين، يعني سبعة تسعة خمسة تلاتة واحد اتنين خمسة"
    assert CODE in spoken_codes(said)


def test_leading_zero_kept():
    assert spoken_codes("صفر تلاتة وخمسين اتنين اتنين") == ["05322"]


@pytest.mark.parametrize("said", [
    "عندك تلاتة فلتر؟",
    "بكام ميتين وخمسين",
    "بين ميتين تلاتمية",
    "تلات تلاف وخمسمية",
    "11 42 7 953 125",
    "عندك فلتر زيت؟",
    "",
])
def test_amounts_and_counts_are_not_codes(said):
    assert spoken_codes(said) == []


def test_one_one_is_two_ones_not_wa_plus_one():
    """«واحد» is not «و» + «احد»: the money reading leaves a part number alone."""
    assert to_digits("واحد واحد اربعة") == "واحد واحد 4"
    assert to_digits("ألف وواحد") == "1001"


def test_written_as_one_for_the_books():
    assert codes_to_digits("بعت 2 " + SAID_BY_DIGIT + " كاش") == "بعت 2 11427953125 كاش"
    assert codes_to_digits("عندك " + SAID_BY_GROUP + "؟") == "عندك 11427953125؟"


@pytest.mark.parametrize("said", [
    "بعت اتنين فلتر زيت بأربعمية وخمسين",
    "مصروف ميتين وخمسين جنيه بنزين",
    "11 42 7 953 125",
])
def test_amounts_stay_words(said):
    assert codes_to_digits(said) == said


def test_a_count_said_right_before_it():
    said = "بعت اتنين " + SAID_BY_DIGIT + " كاش"
    assert "11427953125" in spoken_codes(said)
    # The parts tell which it is: two of 114…, or a part numbered 2114….
    assert codes_to_digits(said, known=lambda c: c == "11427953125") == "بعت 2 11427953125 كاش"
    assert codes_to_digits(said, known=lambda c: c == "211427953125") == "بعت 211427953125 كاش"
    assert codes_to_digits(said) == "بعت 211427953125 كاش"


def test_every_digit_said():
    assert said_digits("صفر عشرة مية وتلاتة وعشرين اربعة خمسة ستة سبعة") == "0101234567"
    assert said_digits("010 1234 5678") == "01012345678"
    assert said_digits("عندك فلتر") == ""


@pytest.mark.parametrize("word", ["واحد", "وخمسين", "تلات", "ميه", "صفر", "زيرو", "12", "١٢", "حداشر"])
def test_a_number_however_it_is_said(word):
    assert is_number_word(word)


@pytest.mark.parametrize("word", ["فلتر", "و", "وكالة", "ورا", ""])
def test_words_that_are_not_numbers(word):
    assert not is_number_word(word)
