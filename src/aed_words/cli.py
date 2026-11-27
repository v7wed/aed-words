"""Command line: read one amount, print it in Arabic words."""

import argparse
import sys

from aed_words.arabic import amount_words
from aed_words.parse import AmountError, parse_amount


def main(argv: list[str] | None = None) -> int:
    """Print the amount in words; return 0 on success, 2 on bad input."""
    parser = argparse.ArgumentParser(
        prog="aed-words", description="Write an AED amount in Arabic words."
    )
    parser.add_argument("amount", help="for example 125.50")
    args = parser.parse_args(argv)

    try:
        dirhams, fils = parse_amount(args.amount)
    except AmountError as error:
        print(f"aed-words: {error}", file=sys.stderr)
        return 2

    print(amount_words(dirhams, fils))
    return 0
