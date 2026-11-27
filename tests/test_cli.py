import pytest

from aed_words.cli import main


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        ("0", "صفر درهم\n"),
        ("1", "درهم واحد\n"),
        ("125", "مئة وخمسة وعشرون درهمًا\n"),
        ("125.50", "مئة وخمسة وعشرون درهمًا وخمسون فلسًا\n"),
    ],
)
def test_prints_words(
    amount: str, expected: str, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main([amount]) == 0
    out, err = capsys.readouterr()
    assert (out, err) == (expected, "")


@pytest.mark.parametrize(
    ("amount", "message"),
    [
        ("-5", "negative"),
        ("abc", "not a valid amount"),
        ("1,000,000,000", "above 999,999,999 dirhams"),
    ],
)
def test_bad_input_goes_to_stderr_with_exit_code_2(
    amount: str, message: str, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main([amount]) == 2
    out, err = capsys.readouterr()
    assert out == ""
    assert message in err
