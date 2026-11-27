import pytest

from aed_words.parse import AmountError, parse_amount


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("0", (0, 0)),
        ("1", (1, 0)),
        ("125", (125, 0)),
        ("999", (999, 0)),
        (" 125 ", (125, 0)),
        ("125.0", (125, 0)),
        ("125.00", (125, 0)),
        ("007", (7, 0)),
        ("125.5", (125, 50)),
        ("125.50", (125, 50)),
        ("0.05", (0, 5)),
        ("0.5", (0, 50)),
        ("999.99", (999, 99)),
        ("0.00", (0, 0)),
        ("1,250.50", (1250, 50)),
        ("1,000,000.05", (1_000_000, 5)),
        ("999,999,999.99", (999_999_999, 99)),
    ],
)
def test_accepts_amounts(text: str, expected: tuple[int, int]) -> None:
    assert parse_amount(text) == expected


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("-5", "negative"),
        ("1.234", "at most 2 decimal places"),
        ("abc", "not a valid amount"),
        ("", "not a valid amount"),
        ("1e3", "not a valid amount"),
        (".5", "not a valid amount"),
        ("5.", "not a valid amount"),
        ("12,34", "not a valid amount"),
        ("1,,000", "not a valid amount"),
        ("١٢٥", "not a valid amount"),
        ("1000000000", "above 999,999,999 dirhams"),
        ("1,000,000,000", "above 999,999,999 dirhams"),
    ],
)
def test_rejects_bad_or_unsupported_amounts(text: str, message: str) -> None:
    with pytest.raises(AmountError, match=message):
        parse_amount(text)
