import pytest

from aed_words.arabic import number_words


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, "صفر"),
        (1, "واحد"),
        (2, "اثنان"),
        (3, "ثلاثة"),
        (9, "تسعة"),
        (10, "عشرة"),
        (11, "أحد عشر"),
        (12, "اثنا عشر"),
        (13, "ثلاثة عشر"),
        (19, "تسعة عشر"),
        (20, "عشرون"),
        (21, "واحد وعشرون"),
        (22, "اثنان وعشرون"),
        (25, "خمسة وعشرون"),
        (99, "تسعة وتسعون"),
        (100, "مئة"),
        (101, "مئة وواحد"),
        (102, "مئة واثنان"),
        (110, "مئة وعشرة"),
        (111, "مئة وأحد عشر"),
        (112, "مئة واثنا عشر"),
        (125, "مئة وخمسة وعشرون"),
        (200, "مئتان"),
        (201, "مئتان وواحد"),
        (300, "ثلاثمئة"),
        (800, "ثمانمئة"),
        (999, "تسعمئة وتسعة وتسعون"),
    ],
)
def test_number_words(n: int, expected: str) -> None:
    assert number_words(n) == expected


@pytest.mark.parametrize("n", [-1, 1000])
def test_number_words_rejects_out_of_range(n: int) -> None:
    with pytest.raises(ValueError, match="supports 0–999"):
        number_words(n)
