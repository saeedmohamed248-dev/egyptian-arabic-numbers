"""Amounts and counts said in words, written as digits."""

import pytest

from arabic_numbers import to_digits


@pytest.mark.parametrize("said,written", [
    ("مية وخمسين جنيه", "150 جنيه"),
    ("ميتين وخمسين", "250"),
    ("ألفين وخمسمية", "2500"),
    ("ألف ونص", "1500"),
    ("مية وربع", "125"),
    ("الفين ونص", "2500"),
    ("تلات تلاف", "3000"),
    ("خمستلاف ونص", "5500"),
    ("خمسة وعشرين", "25"),
    ("خمستاشر", "15"),
    ("اتنين ألف وتلتمية", "2300"),
    ("عشرين ألف", "20000"),
    ("مية ألف", "100000"),
    ("ألف وواحد", "1001"),
    ("مليون ونص", "1500000"),
    ("خمس مية", "500"),
    ("صفر جنيه", "0 جنيه"),
])
def test_egyptian_amounts(said, written):
    assert to_digits(said) == written


@pytest.mark.parametrize("said,written", [
    ("مائتان وخمسون جنيها", "250 جنيها"),
    ("خمسمائة وخمسون", "550"),
    ("مائتين", "200"),
    ("ثلاثة آلاف", "3000"),
    ("عشرة آلاف", "10000"),
    ("خمسة عشر", "15"),
    ("أحد عشر", "11"),
    ("اثنا عشر", "12"),
    ("ست عشرة", "16"),
    ("واحد وعشرين", "21"),
])
def test_standard_arabic_amounts(said, written):
    """The same words as the news reads them, not only the colloquial."""
    assert to_digits(said) == written


@pytest.mark.parametrize("said,written", [
    ("سجل مصروف ميتين وخمسين جنيه بنزين", "سجل مصروف 250 جنيه بنزين"),
    ("اشترينا تلاتة فلتر زيت بسعر خمسمية", "اشترينا 3 فلتر زيت بسعر 500"),
    ("تمن الفلتر ميتين", "تمن الفلتر 200"),
    ("بعته بمية وخمسين،", "بعته بـ 150،"),
])
def test_in_a_sentence(said, written):
    assert to_digits(said) == written


@pytest.mark.parametrize("said,written", [
    ("بعت فلتر زيت بميتين", "بعت فلتر زيت بـ 200"),
    ("اشترينا فلتر بخمسين جنيه", "اشترينا فلتر بـ 50 جنيه"),
    ("بتلات تلاف", "بـ 3000"),
    ("بسعر مية", "بسعر 100"),
])
def test_a_price_joined_to_ba(said, written):
    """«بميتين» is «بـ 200»: the «ب» stays a word, the number becomes a digit."""
    assert to_digits(said) == written


def test_digits_stay_digits():
    assert to_digits("بعت 2 فلتر زيت بسعر 450") == "بعت 2 فلتر زيت بسعر 450"
    assert to_digits("2 ألف") == "2000"


@pytest.mark.parametrize("said", [
    "بعت طرمبة مية",
    "بعت طرمبة مية وفلتر زيت",
    "بعت طرمبة مية و2 فلتر",
    "سجل مصروف مية 50 جنيه",
])
def test_water_is_not_a_hundred(said):
    """«طرمبة مية» is a water pump and «مصروف مية» the water bill."""
    assert "مية" in to_digits(said)


def test_a_hundred_where_a_number_is_said():
    assert to_digits("مية جنيه") == "100 جنيه"
    assert to_digits("مصروف مية وخمسين") == "مصروف 150"


@pytest.mark.parametrize("said", [
    "الست قالت خمس دقايق",
    "تمن الفلتر كام",
    "بست",
    "عشر دقايق",
    "بتمن",
    "نص ساعة",
    "ربع كيلو",
])
def test_short_words_alone_are_words(said):
    """«ست», «خمس», «عشر», «تمن» are ordinary words until a number is said."""
    assert to_digits(said) == said


def test_a_half_only_of_a_hundred_or_more():
    assert to_digits("اتنين ونص") == "2 ونص"


def test_one_of_it_is_not_a_digit():
    assert to_digits("بعت فلتر واحد") == "بعت فلتر واحد"
    assert to_digits("بعت واحد فلتر") == "بعت واحد فلتر"
    assert to_digits("واحد جنيه") == "1 جنيه"


def test_nothing_said():
    assert to_digits("") == ""
    assert to_digits(None) == ""
    assert to_digits("عندك فلتر زيت؟") == "عندك فلتر زيت؟"


def test_diacritics_and_spelling_do_not_matter():
    assert to_digits("مِيتِين وَخَمْسِين") == "250"      # diacritics are ignored
    assert to_digits("ميتين وخمسين") == "250"            # and so is «ة» against «ه»
