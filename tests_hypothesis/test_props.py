"""Лаб 13 — Хэсэг B: Hypothesis property-based тестүүд (calc.py)."""
import pytest
from hypothesis import example, given, settings, strategies as st

import calc

# Спецификацийн хязгаар (calc.py docstring-оос)
SPEC = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}
FIELDS = list(SPEC)
ORDER = "FDCBA"  # муугаас сайн руу


def ref_letter(s):
    """Спецээс шууд бичсэн oracle."""
    if s >= 90:
        return "A"
    if s >= 80:
        return "B"
    if s >= 70:
        return "C"
    if s >= 60:
        return "D"
    return "F"


scores = st.floats(min_value=0, max_value=100, allow_nan=False)
gpas = st.floats(min_value=0, max_value=4, allow_nan=False)
credits = st.integers(min_value=0, max_value=200)
valid_total = st.fixed_dictionaries(
    {f: st.integers(lo, hi) for f, (lo, hi) in SPEC.items()}
)


# P1 [oracle] letter_grade спецтэй таарна
@given(scores)
def test_p1_letter_grade_matches_spec(s):
    assert calc.letter_grade(s) == ref_letter(s)


# P2 [metamorphic] оноо өсөхөд үсгэн дүн муудахгүй
@given(scores, scores)
def test_p2_letter_grade_monotonic(a, b):
    lo, hi = sorted((a, b))
    assert ORDER.index(calc.letter_grade(lo)) <= ORDER.index(calc.letter_grade(hi))


# P3 [error contract] 0-100-аас гадуур бол ValueError
@given(
    st.one_of(
        st.floats(min_value=-1e6, max_value=-1e-6),
        st.floats(min_value=100.000001, max_value=1e6),
    )
)
def test_p3_letter_grade_out_of_range_raises(s):
    with pytest.raises(ValueError):
        calc.letter_grade(s)


# P4 [invariant + metamorphic] gpa 0-4 хооронд, дарааллаас үл хамаарна
@given(st.lists(scores, min_size=1, max_size=20), st.randoms())
def test_p4_gpa_range_and_order_independent(lst, rnd):
    g = calc.gpa(lst)
    assert 0 <= g <= 4
    shuffled = lst[:]
    rnd.shuffle(shuffled)
    assert calc.gpa(shuffled) == pytest.approx(g)


# P5a [invariant] зөрчилтэй бол тэтгэлэг үргэлж 0
@given(gpas, credits)
def test_p5a_violation_always_zero(g, c):
    assert calc.scholarship(g, c, True) == 0


# P5b [metamorphic] gpa өсөхөд тэтгэлэг буурахгүй
@given(gpas, gpas, credits)
def test_p5b_scholarship_monotonic_in_gpa(a, b, c):
    lo, hi = sorted((a, b))
    assert calc.scholarship(lo, c, False) <= calc.scholarship(hi, c, False)


# P6 [oracle + invariant] зөв оролтод нийлбэр буцаана, 0-100 хооронд
@given(valid_total)
def test_p6_total_is_sum_and_in_range(d):
    t = calc.total_score(**d)
    assert t == sum(d.values())
    assert 0 <= t <= 100


# P7 [error contract] талбар бүрийг өргөн муж (-1000..1000) + хязгаарын орчим (-20..60)-аар шалгана:
#   специйн хязгаарт бол хүлээн авна (0-100), гадуур бол ValueError
@pytest.mark.xfail(strict=True, reason="BUG: total_score lab 41-50-ыг хүлээн авдаг (спец 0-40)")
@example(field="lab", value=41, base={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0})
@settings(max_examples=500)
@given(st.sampled_from(FIELDS), st.one_of(st.integers(-1000, 1000), st.integers(-20, 60)), valid_total)
def test_p7_total_score_field_contract(field, value, base):
    args = dict(base)
    args[field] = value
    lo, hi = SPEC[field]
    if lo <= value <= hi:
        assert 0 <= calc.total_score(**args) <= 100
    else:
        with pytest.raises(ValueError):
            calc.total_score(**args)


# P8 [error contract] хоосон жагсаалтад gpa ValueError
def test_p8_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# P9 [error contract] scholarship: gpa 0-4-ээс гадуур эсвэл credits<0 бол ValueError
@given(
    st.one_of(
        st.tuples(st.floats(min_value=-1e6, max_value=-1e-6), credits),
        st.tuples(st.floats(min_value=4.000001, max_value=1e6), credits),
        st.tuples(gpas, st.integers(min_value=-1000, max_value=-1)),
    ),
    st.booleans(),
)
def test_p9_scholarship_invalid_raises(gc, violation):
    g, c = gc
    with pytest.raises(ValueError):
        calc.scholarship(g, c, violation)


# P10 [error contract] total_score: аль ч талбар сөрөг бол ValueError (доод хязгаар)
@given(st.sampled_from(FIELDS), st.integers(-1000, -1), valid_total)
def test_p10_total_score_negative_field_raises(field, value, base):
    args = dict(base)
    args[field] = value
    with pytest.raises(ValueError):
        calc.total_score(**args)
