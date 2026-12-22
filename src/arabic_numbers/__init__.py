"""Egyptian Arabic numbers: read them as digits, write digits back as words.

    >>> from arabic_numbers import to_digits, to_words
    >>> to_digits("سجل مصروف ميتين وخمسين جنيه بنزين")
    'سجل مصروف 250 جنيه بنزين'
    >>> to_words(250)
    'ميتين وخمسين'

Speech recognition writes what it hears in words; bookkeeping wants digits. The
hard part is not the arithmetic, it is that the same word is often an ordinary
noun too - «مية» is a hundred and also water, «ست» is six and also a lady - so a
number is only read where a number is being said.
"""

from .parse import (codes_to_digits, is_number_word, said_digits, spoken_codes,
                    to_digits)
from .words import MOST, to_words, words

__all__ = ["to_digits", "to_words", "words", "spoken_codes", "codes_to_digits",
           "said_digits", "is_number_word", "MOST"]
__version__ = "1.0.0"
