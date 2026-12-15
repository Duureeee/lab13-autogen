import pytest

import calc

BUG = pytest.mark.xfail(strict=True, reason="calc.py bug: lab >40 (up to 50) accepted, spec 0-40")


# --- letter_grade ---

@pytest.mark.parametrize(
    "score, expected",
    [
        (90, "A"),
        (95, "A"),
        (100, "A"),
        (80, "B"),
        (85, "B"),
        (89.99, "B"),
        (70, "C"),
        (75, "C"),
        (79.99, "C"),
        (60, "D"),
        (65, "D"),
        (69.99, "D"),
        (0, "F"),
        (30, "F"),
        (59.99, "F"),
    ],
)
def test_letter_grade_boundaries_and_valid(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("invalid_score", [-0.01, -1, -100, 100.01, 101, 150])
def test_letter_grade_out_of_range_raises_value_error(invalid_score):
    with pytest.raises(ValueError):
        calc.letter_grade(invalid_score)


# --- gpa ---

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([0], 0.0),
        ([95, 85, 75, 65], 2.5),
        ([100, 50], 2.0),
        ([90, 80, 70, 60, 0], 2.0),
    ],
)
def test_gpa_valid(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises_value_error():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("bad_scores", [[-1], [101], [90, 105], [-0.1, 80]])
def test_gpa_invalid_score_raises_value_error(bad_scores):
    with pytest.raises(ValueError):
        calc.gpa(bad_scores)


# --- scholarship ---

@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        # 100% tier boundaries
        (3.8, 15, False, 100),
        (4.0, 21, False, 100),
        # Violation overrides high GPA & credits
        (4.0, 20, True, 0),
        (3.5, 15, True, 0),
        (3.1, 10, True, 0),
        # 70% tier boundaries
        (3.4, 12, False, 70),
        (3.79, 12, False, 70),
        (3.8, 14, False, 70),
        # 50% tier boundaries
        (3.0, 0, False, 50),
        (3.39, 11, False, 50),
        (3.5, 11, False, 50),
        # 0% tier boundaries
        (0.0, 0, False, 0),
        (2.99, 20, False, 0),
    ],
)
def test_scholarship_rules_and_boundaries(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits, has_violation",
    [
        (-0.01, 15, False),
        (-1.0, 12, True),
        (4.01, 15, False),
        (5.0, 10, False),
        (3.5, -1, False),
        (3.5, -0.01, True),
    ],
)
def test_scholarship_out_of_range_raises_value_error(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


# --- total_score ---

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_valid_and_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(5, 40.01, 5, 5, 15, marks=BUG),
        pytest.param(5, 41, 5, 5, 15, marks=BUG),
        pytest.param(5, 50, 5, 5, 15, marks=BUG),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_out_of_range_raises_value_error(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# ===== Coverage feedback iteration (Gemini-ийн 2-р хариу) =====
# Тэмдэглэл: lab=41 тохиолдлууд calc.py-ийн алдааг барьдаг тул BUG (xfail strict) болгов.

@pytest.mark.parametrize(
    "score, expected",
    [
        (89.9999, "B"),
        (90.0, "A"),
        (79.9999, "C"),
        (80.0, "B"),
        (69.9999, "D"),
        (70.0, "C"),
        (59.9999, "F"),
        (60.0, "D"),
        (0.0, "F"),
        (100.0, "A"),
    ],
)
def test_letter_grade_exact_epsilon_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        # 100% <-> 70% яг хил дээрх шилжилт
        (3.8, 15, False, 100),
        (3.7999, 15, False, 70),
        (3.8, 14.9999, False, 70),
        # 70% <-> 50% яг хил дээрх шилжилт
        (3.4, 12, False, 70),
        (3.3999, 12, False, 50),
        (3.4, 11.9999, False, 50),
        # 50% <-> 0% яг хил дээрх шилжилт
        (3.0, 0, False, 50),
        (2.9999, 30, False, 0),
        # Зөрчилтэй үед яг хил дээрх утгууд 0 буцаах
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 0, True, 0),
    ],
)
def test_scholarship_exact_epsilon_boundaries(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        # Доод хил - 1
        (-1, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 0, -1),
        # Дээд хил + 1 (бусад талбар дээд хил дээр)
        (11, 40, 10, 10, 30),
        pytest.param(10, 41, 10, 10, 30, marks=BUG),
        (10, 40, 11, 10, 30),
        (10, 40, 10, 11, 30),
        (10, 40, 10, 10, 31),
        # Дээд хил + 1 (бусад талбар доод хил дээр)
        (11, 0, 0, 0, 0),
        pytest.param(0, 41, 0, 0, 0, marks=BUG),
        (0, 0, 11, 0, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_off_by_one_boundaries_raise(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        # Нэг талбар дээд хил дээр, бусад нь 0
        (0, 0, 0, 0, 0, 0),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        # Нэг талбар 0, бусад нь дээд хил дээр
        (0, 40, 10, 10, 30, 90),
        (10, 0, 10, 10, 30, 60),
        (10, 40, 0, 10, 30, 90),
        (10, 40, 10, 0, 30, 90),
        (10, 40, 10, 10, 0, 70),
        (10, 40, 10, 10, 30, 100),
    ],
)
def test_total_score_exact_boundaries_and_range_invariant(
    att, lab, quiz1, quiz2, exam, expected
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


def test_total_score_invariant_across_grid():
    for att in (0, 5, 10):
        for lab in (0, 20, 40):
            for quiz1 in (0, 5, 10):
                for quiz2 in (0, 5, 10):
                    for exam in (0, 15, 30):
                        res = calc.total_score(att, lab, quiz1, quiz2, exam)
                        assert 0 <= res <= 100
                        assert res == att + lab + quiz1 + quiz2 + exam
