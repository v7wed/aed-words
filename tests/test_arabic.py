import pytest

from aed_words.arabic import DIRHAM, FILS, amount_words, counted, number_words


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


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, "صفر درهم"),
        (1, "درهم واحد"),
        (2, "درهمان"),
        (3, "ثلاثة دراهم"),
        (10, "عشرة دراهم"),
        (11, "أحد عشر درهمًا"),
        (99, "تسعة وتسعون درهمًا"),
        (100, "مئة درهم"),
        (101, "مئة وواحد درهم"),
        (102, "مئة واثنان درهم"),
        (103, "مئة وثلاثة دراهم"),
        (110, "مئة وعشرة دراهم"),
        (111, "مئة وأحد عشر درهمًا"),
        (125, "مئة وخمسة وعشرون درهمًا"),
        (200, "مئتا درهم"),
        (201, "مئتان وواحد درهم"),
        (202, "مئتان واثنان درهم"),
        (300, "ثلاثمئة درهم"),
        (999, "تسعمئة وتسعة وتسعون درهمًا"),
    ],
)
def test_counted_dirhams(n: int, expected: str) -> None:
    assert counted(n, DIRHAM) == expected


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (1, "فلس واحد"),
        (2, "فلسان"),
        (3, "ثلاثة فلوس"),
        (10, "عشرة فلوس"),
        (11, "أحد عشر فلسًا"),
        (50, "خمسون فلسًا"),
        (99, "تسعة وتسعون فلسًا"),
    ],
)
def test_counted_fils(n: int, expected: str) -> None:
    assert counted(n, FILS) == expected


@pytest.mark.parametrize(
    ("dirhams", "fils", "expected"),
    [
        (125, 50, "مئة وخمسة وعشرون درهمًا وخمسون فلسًا"),
        (0, 50, "خمسون فلسًا"),
        (0, 0, "صفر درهم"),
        (125, 0, "مئة وخمسة وعشرون درهمًا"),
        (1, 1, "درهم واحد وفلس واحد"),
        (2, 2, "درهمان وفلسان"),
        (3, 5, "ثلاثة دراهم وخمسة فلوس"),
        (999, 99, "تسعمئة وتسعة وتسعون درهمًا وتسعة وتسعون فلسًا"),
    ],
)
def test_amount_words(dirhams: int, fils: int, expected: str) -> None:
    assert amount_words(dirhams, fils) == expected
