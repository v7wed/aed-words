"""Turn the user's amount text into whole dirhams and fils."""

import re
from decimal import Decimal

from aed_words.arabic import MAX_NUMBER

# ASCII digits only (\d would also match Arabic-Indic digits), optional correctly
# grouped thousands commas, then up to 2 decimals.
AMOUNT_PATTERN = re.compile(r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]{1,2})?")
TOO_MANY_DECIMALS_PATTERN = re.compile(r"[0-9,]+\.[0-9]{3,}")

# The dirham limit is whatever arabic.py can write (MAX_NUMBER), so the two
# cannot drift apart. FILS_SUPPORTED is temporary until the fils feature.
FILS_SUPPORTED = False


class AmountError(ValueError):
    """The amount text cannot be converted; the message is shown to the user."""


def parse_amount(text: str) -> tuple[int, int]:
    """Return (dirhams, fils) for an amount such as "125", "125.5" or "1,250.50"."""
    cleaned = text.strip()
    if cleaned.startswith("-"):
        raise AmountError(f"negative amounts are not allowed: {text!r}")
    if TOO_MANY_DECIMALS_PATTERN.fullmatch(cleaned):
        raise AmountError(f"at most 2 decimal places are allowed: {text!r}")
    if not AMOUNT_PATTERN.fullmatch(cleaned):
        raise AmountError(f"not a valid amount: {text!r}")

    value = Decimal(cleaned.replace(",", ""))
    dirhams = int(value)
    fils = int((value - dirhams) * 100)

    if dirhams > MAX_NUMBER:
        raise AmountError(
            f"amounts above {MAX_NUMBER} dirhams are not supported yet: {text!r}"
        )
    if fils and not FILS_SUPPORTED:
        raise AmountError(f"fils are not supported yet: {text!r}")
    return dirhams, fils
