"""Digits written back as the words a person says."""

import pytest

from arabic_numbers import to_words, words


@pytest.mark.parametrize("n,said", [
    (0, "صفر"),
    (1, "واحد"),
    (11, "حداشر"),
    (13, "تلاتاشر"),
    (25, "خمسة وعشرين"),
    (100, "مية"),
    (150, "مية وخمسين"),
    (250, "ميتين وخمسين"),
    (953, "تسعمية وتلاتة وخمسين"),
    (1000, "ألف"),
    (1500, "ألف وخمسمية"),
    (2000, "ألفين"),
    (3000, "تلات تلاف"),
    (11000, "حداشر ألف"),
    (25000, "خمسة وعشرين ألف"),
    (100000, "مية ألف"),
    (999999, "تسعمية وتسعة وتسعين ألف وتسعمية وتسعة وتسعين"),
])
def test_said_the_egyptian_way(n, said):
    assert to_words(n) == said


def test_every_part_after_the_first_is_joined_with_wa():
    assert words(1234) == ["ألف", "وميتين", "وأربعة", "وتلاتين"]


@pytest.mark.parametrize("n", [-1, 1_000_000, 5_000_000])
def test_out_of_range(n):
    with pytest.raises(ValueError):
        to_words(n)


def test_accepts_anything_int_like():
    assert to_words("250") == "ميتين وخمسين"
