import pytest

import calc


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
        (5, 40.01, 5, 5, 15),
        (5, 41, 5, 5, 15),
        (5, 50, 5, 5, 15),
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
