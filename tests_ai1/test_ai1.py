import pytest
import calc


# =========================
# letter_grade() tests
# =========================

@pytest.mark.parametrize("score, expected", [
    (0, "F"),
    (59.99, "F"),
    (60, "D"),
    (69.99, "D"),
    (70, "C"),
    (79.99, "C"),
    (80, "B"),
    (89.99, "B"),
    (90, "A"),
    (100, "A"),
])
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, -0.01, 100.01, 101])
def test_letter_grade_invalid_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# =========================
# gpa() tests
# =========================

def test_gpa_all_grades():
    assert calc.gpa([95, 85, 75, 65, 50]) == 2.0


def test_gpa_single_grade():
    assert calc.gpa([95]) == 4.0


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_invalid_score():
    with pytest.raises(ValueError):
        calc.gpa([90, 105])


# =========================
# scholarship() tests
# =========================

@pytest.mark.parametrize("gpa_val, credits, expected", [
    (3.8, 15, 100),
    (4.0, 20, 100),
    (3.8, 14, 70),
    (3.4, 12, 70),
    (3.4, 11, 50),
    (3.0, 0, 50),
    (2.99, 15, 0),
    (0, 0, 0),
])
def test_scholarship_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


def test_scholarship_with_violation():
    assert calc.scholarship(4.0, 20, True) == 0


@pytest.mark.parametrize("gpa_val, credits", [
    (-0.01, 15),
    (4.01, 15),
    (3.5, -1),
])
def test_scholarship_invalid_input(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_scholarship_minimum_gpa():
    assert calc.scholarship(0, 0, False) == 0


def test_scholarship_maximum_gpa():
    assert calc.scholarship(4, 15, False) == 100


# =========================
# total_score() tests
# =========================

def test_total_score_minimum():
    assert calc.total_score(0, 0, 0, 0, 0) == 0


def test_total_score_maximum():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_normal():
    result = calc.total_score(8, 35, 9, 8, 25)
    assert result == 85
    assert 0 <= result <= 100


@pytest.mark.parametrize("att", [-0.01, 10.01])
def test_total_score_invalid_attendance(att):
    with pytest.raises(ValueError):
        calc.total_score(att, 20, 5, 5, 20)


@pytest.mark.parametrize("lab", [-0.01, 40.01, 50])
def test_total_score_invalid_lab(lab):
    with pytest.raises(ValueError):
        calc.total_score(5, lab, 5, 5, 20)


@pytest.mark.parametrize("quiz1", [-0.01, 10.01])
def test_total_score_invalid_quiz1(quiz1):
    with pytest.raises(ValueError):
        calc.total_score(5, 20, quiz1, 5, 20)


@pytest.mark.parametrize("quiz2", [-0.01, 10.01])
def test_total_score_invalid_quiz2(quiz2):
    with pytest.raises(ValueError):
        calc.total_score(5, 20, 5, quiz2, 20)


@pytest.mark.parametrize("exam", [-0.01, 30.01])
def test_total_score_invalid_exam(exam):
    with pytest.raises(ValueError):
        calc.total_score(5, 20, 5, 5, exam)
