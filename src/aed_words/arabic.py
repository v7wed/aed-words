"""Write numbers, and numbers with their counted noun, in Arabic words."""

from typing import NamedTuple


class Noun(NamedTuple):
    """The forms of a masculine counted noun."""

    singular: str
    dual: str
    plural: str
    accusative: str


DIRHAM = Noun(singular="درهم", dual="درهمان", plural="دراهم", accusative="درهمًا")
FILS = Noun(singular="فلس", dual="فلسان", plural="فلوس", accusative="فلسًا")

ZERO = "صفر"
ONES = ("", "واحد", "اثنان", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة", "ثمانية", "تسعة")
TEENS = (
    "عشرة",
    "أحد عشر",
    "اثنا عشر",
    "ثلاثة عشر",
    "أربعة عشر",
    "خمسة عشر",
    "ستة عشر",
    "سبعة عشر",
    "ثمانية عشر",
    "تسعة عشر",
)
TENS = (
    "",
    "",
    "عشرون",
    "ثلاثون",
    "أربعون",
    "خمسون",
    "ستون",
    "سبعون",
    "ثمانون",
    "تسعون",
)
HUNDREDS = (
    "",
    "مئة",
    "مئتان",
    "ثلاثمئة",
    "أربعمئة",
    "خمسمئة",
    "ستمئة",
    "سبعمئة",
    "ثمانمئة",
    "تسعمئة",
)
# 200 before a noun drops its ن (iḍāfa): مئتا درهم.
TWO_HUNDRED_BEFORE_NOUN = "مئتا"
AND = "و"
MAX_NUMBER = 999


def counted(n: int, noun: Noun) -> str:
    """Return n with its counted noun, e.g. 103 -> "مئة وثلاثة دراهم"."""
    if n == 1:
        return f"{noun.singular} {ONES[1]}"
    if n == 2:
        return noun.dual
    if n == 200:
        return f"{TWO_HUNDRED_BEFORE_NOUN} {noun.singular}"

    # The noun agrees with the last part of the number.
    last = n % 100
    if 3 <= last <= 10:
        form = noun.plural
    elif last >= 11:
        form = noun.accusative
    else:  # 0, hundreds, and compounds ending in 1 or 2
        form = noun.singular
    return f"{number_words(n)} {form}"


def amount_words(dirhams: int, fils: int) -> str:
    """Return the amount in words, leaving out a zero part ("صفر درهم" if both are)."""
    if not fils:
        return counted(dirhams, DIRHAM)
    if not dirhams:
        return counted(fils, FILS)
    return f"{counted(dirhams, DIRHAM)} {AND}{counted(fils, FILS)}"


def number_words(n: int) -> str:
    """Return n (0–999) in Arabic words, e.g. 125 -> "مئة وخمسة وعشرون"."""
    if not 0 <= n <= MAX_NUMBER:
        raise ValueError(f"number_words supports 0–{MAX_NUMBER}, got {n}")
    if n == 0:
        return ZERO

    hundreds, rest = divmod(n, 100)
    parts = []
    if hundreds:
        parts.append(HUNDREDS[hundreds])
    if rest:
        parts.append(_below_hundred(rest))
    return f" {AND}".join(parts)


def _below_hundred(n: int) -> str:
    if n < 10:
        return ONES[n]
    if n < 20:
        return TEENS[n - 10]
    tens, ones = divmod(n, 10)
    if ones:
        return f"{ONES[ones]} {AND}{TENS[tens]}"
    return TENS[tens]
