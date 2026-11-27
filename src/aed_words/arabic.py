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
THOUSAND = Noun(singular="ألف", dual="ألفان", plural="آلاف", accusative="ألفًا")
MILLION = Noun(singular="مليون", dual="مليونان", plural="ملايين", accusative="مليونًا")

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
AND = "و"
MAX_NUMBER = 999_999_999


def counted(n: int, noun: Noun) -> str:
    """Return n with its counted noun, e.g. 103 -> "مئة وثلاثة دراهم"."""
    if n == 1:
        return f"{noun.singular} {ONES[1]}"
    return _with_noun(n, noun, before_noun=False)


def amount_words(dirhams: int, fils: int) -> str:
    """Return the amount in words, leaving out a zero part ("صفر درهم" if both are)."""
    if not fils:
        return counted(dirhams, DIRHAM)
    if not dirhams:
        return counted(fils, FILS)
    return f"{counted(dirhams, DIRHAM)} {AND}{counted(fils, FILS)}"


def number_words(n: int, before_noun: bool = False) -> str:
    """Return n in Arabic words, e.g. 2500 -> "ألفان وخمسمئة".

    With before_noun, the last word takes the form it has right before a
    counted noun (iḍāfa): ألفان -> ألفا, أحد عشر ألفًا -> أحد عشر ألف.
    """
    if not 0 <= n <= MAX_NUMBER:
        raise ValueError(f"number_words supports 0–{MAX_NUMBER:,}, got {n}")
    if n == 0:
        return ZERO

    millions, rest = divmod(n, 1_000_000)
    thousands, units = divmod(rest, 1000)
    parts = []
    if millions:
        parts.append(_with_noun(millions, MILLION, before_noun and not rest))
    if thousands:
        parts.append(_with_noun(thousands, THOUSAND, before_noun and not units))
    if units:
        parts.append(_below_thousand(units, before_noun))
    return f" {AND}".join(parts)


def _with_noun(n: int, noun: Noun, before_noun: bool) -> str:
    """n followed by noun; a count of 1 is the bare noun (ألف, not ألف واحد).

    before_noun: another noun follows this one, so it takes the construct form.
    """
    if n == 1:
        return noun.singular
    if n == 2:
        return _construct(noun.dual) if before_noun else noun.dual

    # The noun agrees with the last part of the number.
    last = n % 100
    if 3 <= last <= 10:
        form = noun.plural
    elif last >= 11 and not before_noun:
        form = noun.accusative
    else:  # 0, hundreds, compounds ending in 1 or 2, or tanween dropped before a noun
        form = noun.singular
    return f"{number_words(n, before_noun=True)} {form}"


def _construct(dual: str) -> str:
    """A dual drops its final ن before a noun (iḍāfa): مئتان -> مئتا."""
    return dual.removesuffix("ن")


def _below_thousand(n: int, before_noun: bool) -> str:
    hundreds, rest = divmod(n, 100)
    parts = []
    if hundreds:
        word = HUNDREDS[hundreds]
        parts.append(
            _construct(word) if hundreds == 2 and before_noun and not rest else word
        )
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
