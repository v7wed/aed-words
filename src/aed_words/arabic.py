"""Write numbers in Arabic words."""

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
MAX_NUMBER = 999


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
