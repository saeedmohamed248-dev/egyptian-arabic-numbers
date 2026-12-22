# egyptian-arabic-numbers

[![CI](https://github.com/saeedmohamed248-dev/egyptian-arabic-numbers/actions/workflows/ci.yml/badge.svg)](https://github.com/saeedmohamed248-dev/egyptian-arabic-numbers/actions/workflows/ci.yml)

Reads numbers written in Arabic words as digits, and writes digits back as the words a person actually says. Built for Arabic speech recognition: the recogniser returns «مية وخمسين جنيه» and the database wants `150`.

The arithmetic is trivial. The hard part is that half the number words in Arabic are also ordinary nouns, so the same sentence means different things depending on what surrounds it: «مية» is a hundred and also water, «ست» is six and also a lady, «خمس» is five and also a word for "some". A converter that ignores this turns «بعت طرمبة مية» (I sold a water pump) into "I sold a pump 100". This library reads a number only where a number is being said, and it knows both the colloquial Egyptian and the modern-standard forms, because people mix them in one sentence.

```python
>>> from arabic_numbers import to_digits, to_words

>>> to_digits("سجل مصروف ميتين وخمسين جنيه بنزين")
'سجل مصروف 250 جنيه بنزين'

>>> to_digits("بعت طرمبة مية")          # a water pump, not a hundred
'بعت طرمبة مية'

>>> to_words(953)
'تسعمية وتلاتة وخمسين'

>>> to_digits(to_words(953) + " جنيه")
'953 جنيه'
```

Pure Python, no dependencies, works on 3.9 and later.

## Install

```bash
pip install git+https://github.com/saeedmohamed248-dev/egyptian-arabic-numbers.git
```

Or from a checkout, with the tests:

```bash
git clone https://github.com/saeedmohamed248-dev/egyptian-arabic-numbers.git
cd egyptian-arabic-numbers
python -m pip install -e ".[test]"
python -m pytest
```

## What it reads

| Said | Written | Why |
|---|---|---|
| `مية وخمسين جنيه` | `150 جنيه` | a number is being said |
| `ألفين وخمسمية` | `2500` | |
| `ألف ونص` | `1500` | a half counts from a hundred up |
| `مية وربع` | `125` | |
| `تلات تلاف` | `3000` | short form before «تلاف» |
| `خمستلاف ونص` | `5500` | written as one word |
| `مائتان وخمسون` | `250` | the standard form, not only the colloquial |
| `أحد عشر` / `حداشر` | `11` | both spellings |
| `اتنين ألف وتلتمية` | `2300` | |
| `مية ألف` | `100000` | |
| `2 ألف` | `2000` | a digit used as a count |
| `بعته بمية وخمسين،` | `بعته بـ 150،` | a price joined to «ب», punctuation kept |

And what it deliberately leaves alone:

| Said | Written | Why |
|---|---|---|
| `بعت طرمبة مية` | unchanged | «مية» here is water |
| `سجل مصروف مية 50 جنيه` | unchanged | the water bill, not 100 |
| `بعت طرمبة مية و2 فلتر` | unchanged | a following count does not make it a number |
| `مية جنيه` | `100 جنيه` | money is what makes a bare «مية» a number |
| `بعت فلتر واحد` | unchanged | «واحد» here is "one of it" |
| `واحد جنيه` | `1 جنيه` | money follows, so it is a number |
| `الست قالت خمس دقايق` | unchanged | «ست» a lady, «خمس» a word |
| `عشر دقايق` / `نص ساعة` / `ربع كيلو` | unchanged | short forms with no number around them |
| `اتنين ونص` | `2 ونص` | a half is money only from a hundred up |

The rule behind the table: a word that is also a noun becomes a number only when something anchors it — another number beside it («مية وخمسين»), a currency or price word after it («جنيه», «بسعر»), or a multiplier («مية ألف»).

## Round trip

The two directions are tested against each other, which is the reason to have both in one package: what a person said is what gets written down, and what gets written down is what a person would say back.

```python
>>> to_digits(to_words(250) + " جنيه")
'250 جنيه'
```

The property test covers every number under a thousand exhaustively, a thousand more across the rest of the range, and then random integers with Hypothesis.

## Part numbers read aloud

A part number is not an amount, and reading it with the money rules above is wrong. People say it digit by digit, or in the groups it is printed in:

```python
>>> spoken_codes("رقمها واحد واحد اربعة اتنين سبعة تسعة خمسة تلاتة واحد اتنين خمسة")
['11427953125', '1427953125']

>>> codes_to_digits("بعت 2 واحد واحد اربعة اتنين سبعة تسعة خمسة تلاتة واحد اتنين خمسة كاش")
'بعت 2 11427953125 كاش'
```

The two results in the first example are the same words read two ways: the code itself, and the code without a count said right before it, because «بعت اتنين ١١٤…» is either two of that part or a part numbered 2114…. Pass `known=` — a lookup that says whether a part has that number — and the library picks the right one:

```python
>>> said = "بعت اتنين واحد واحد اربعة اتنين سبعة تسعة خمسة تلاتة واحد اتنين خمسة كاش"
>>> codes_to_digits(said, known=lambda code: code == "11427953125")
'بعت 2 11427953125 كاش'
```

`said_digits` collects every digit said, for phone numbers: `said_digits("صفر عشرة اتنين اتنين …")` gives `01022…`.

## What it does not do

- Writes and reads 0 to 999,999. Above that the phrasing varies too much to be worth guessing.
- Reads what people say; it does not add diacritics or generate every regional variant. Egyptian colloquial and standard Arabic forms are both recognised on input.
- Does not decide what a number means in your domain — whether `150` is a price, a quantity or a count is yours to interpret.
- A bare «مية» with nothing around it stays a word. That is the intended behaviour, not a gap: it is the most common false positive in this language.

## What this fixed

The reader and the writer were first written separately, in a workshop voice assistant that took spoken expenses and read amounts back aloud. Making them round-trip against each other turned up two bugs that had been invisible while each half was used on its own:

- The writer produced «تسعمية تلاتة وخمسين» with no «و» between the parts, and the reader could not parse that back - it read the hundreds and stopped at 900, silently losing the rest. Every part is now joined with «و», and the round trip is a test.
- 13 was written «تلاتاشر», but the reader only knew «تلتاشر». A thirteenth of anything came back as words. Both spellings are in the table now, with a test.

## Tests

```bash
python -m pytest
```

117 tests: the disambiguation cases above one by one, the round trip, part numbers, and property tests with Hypothesis over the whole range.

The badge runs those same tests on GitHub Actions, on Python 3.9, 3.10, 3.11, 3.12 and 3.13, on every push to `main` and every pull request. The round trip is part of that run, so a green badge means the two directions still agree on every version.

## Licence

MIT.
