"""Write a number the way it is said in Egyptian Arabic.

    >>> to_words(250)
    'ميتين وخمسين'
    >>> to_words(1500)
    'ألف ونص'

This is the other direction of `to_digits`, and the two are meant to be used
together: read what a person said, and say back what you are about to record.
The vocabulary is the colloquial one people actually speak - «ميتين» rather
than «مائتين», «حداشر» rather than «أحد عشر» - and every part after the first
is joined with «و».
"""

from __future__ import annotations

ONES = ["", "واحد", "اتنين", "تلاتة", "أربعة", "خمسة", "ستة", "سبعة", "تمانية", "تسعة", "عشرة",
        "حداشر", "اتناشر", "تلاتاشر", "أربعتاشر", "خمستاشر", "ستاشر", "سبعتاشر", "تمنتاشر", "تسعتاشر"]
TENS = ["", "", "عشرين", "تلاتين", "أربعين", "خمسين", "ستين", "سبعين", "تمانين", "تسعين"]
HUNDREDS = ["", "مية", "ميتين", "تلتمية", "ربعمية", "خمسمية", "ستمية", "سبعمية", "تمنمية", "تسعمية"]
THOUSANDS = ["", "ألف", "ألفين", "تلات تلاف", "أربع تلاف", "خمس تلاف", "ست تلاف", "سبع تلاف",
             "تمن تلاف", "تسع تلاف", "عشر تلاف"]
THOUSAND = "ألف"                      # «حداشر ألف», «مية وخمسين ألف»
ZERO = "صفر"
MOST = 999_999


def _below_thousand(n: int) -> list:
    """The parts of a number under a thousand, in the order they are said."""
    parts = []
    if n >= 100:
        parts.append(HUNDREDS[n // 100])
        n %= 100
    if n >= 20:
        if n % 10:
            parts.append(ONES[n % 10])           # «خمسة وعشرين»: the one first
        parts.append(TENS[n // 10])
    elif n:
        parts.append(ONES[n])
    return parts


def words(n: int) -> list:
    """`n` (0…999999) as the parts it is said in, each after the first with its «و»."""
    n = int(n)
    if not 0 <= n <= MOST:
        raise ValueError(f"{n}: only 0…{MOST} is written here")
    if n == 0:
        return [ZERO]
    thousands, rest = n // 1000, n % 1000
    said = []                                   # (the part, joined to what is before it with «و»?)
    if 1 <= thousands <= 10:
        said.append((THOUSANDS[thousands], True))
    elif thousands:
        said += [(w, True) for w in _below_thousand(thousands)] + [(THOUSAND, False)]   # «حداشر ألف»
    said += [(w, True) for w in _below_thousand(rest)]
    return [said[0][0]] + [("و" + w) if joined else w for w, joined in said[1:]]


def to_words(n: int) -> str:
    """`n` (0…999999) as one string, the way it is said.

    >>> to_words(953)
    'تسعمية وتلاتة وخمسين'
    """
    return " ".join(words(n))
