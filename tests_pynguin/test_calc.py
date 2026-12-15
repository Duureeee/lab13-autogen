#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x02\xb1\xa6\xca/\x80\xc9\x81M\\7\xde\xb8\xb5:X\xe5\x0cr")


def test_1():
    var_0 = calc_.scholarship(
        gpa_val=2, credits=True, has_violation=complex(1375.8812, 146.3)
    )
    assert var_0 == 0
    var_48 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=True, quiz2=var_0, exam=var_0
    )
    assert var_48 == 1


def test_2():
    var_0 = calc_.scholarship(
        gpa_val=2, credits=True, has_violation=complex(1375.8812, 146.3)
    )
    assert var_0 == 0


def test_3():
    var_0 = calc_.scholarship(gpa_val=3, credits=1885, has_violation=0)
    assert var_0 == 50
    var_72 = calc_.letter_grade(score=var_0)
    assert var_72 == "F"


def test_4():
    var_0 = False
    var_48 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=True, quiz2=var_0, exam=var_0
    )
    assert var_48 == 1
    var_53 = calc_.scholarship(gpa_val=2, credits=var_48, has_violation=var_0)
    assert var_53 == 0
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-2339)


def test_5():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=1476.3, has_violation=None)
    assert var_0 == 100
    var_1 = calc_.letter_grade(score=var_0)
    assert var_1 == "A"


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b'GRm\rWb\xee\xb9"\xf1\xf6\xea3^\x86')


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=1476.3, has_violation=None)
    assert var_0 == 100
    var_27 = calc_.gpa(scores={True})
    assert var_27 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_28 = set
    calc_.total_score(
        att=var_27, lab=var_28, quiz1="a0wF\r*(+#we)F", quiz2=var_27, exam=var_28
    )


def test_9():
    var_0 = calc_.scholarship(
        gpa_val=2, credits=True, has_violation=complex(1375.8812, 146.3)
    )
    assert var_0 == 0
    var_48 = calc_.total_score(
        att=var_0, lab=True, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_48 == 1
    var_49 = object
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-4511.06, credits=var_0, has_violation=var_49)


def test_10():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=1476.3, has_violation=None)
    assert var_0 == 100
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=var_0, credits="Шалгалт 0-30 хоорондBA", has_violation={}
        )


def test_11():
    var_0 = calc_.scholarship(gpa_val=3, credits=1885, has_violation=0)
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab={"Сорил 0-10 хооронд": "Шалгалт 0-30 хооронд"},
            quiz1=var_0,
            quiz2={},
            exam=(0, -109.63),
        )


def test_12():
    var_9 = calc_.gpa(scores={True, 65})
    assert var_9 == pytest.approx(0.5, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.letter_grade(score=1847.57)


def test_13():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-234, has_violation=calc_.letter_grade)


def test_14():
    var_40 = int
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=False,
            quiz1=-671.28,
            quiz2=var_40,
            exam="\x0bZpw3y4\t|d_ZKm}_4",
        )


def test_15():
    var_0 = calc_.scholarship(
        gpa_val=2, credits=True, has_violation=complex(1375.8812, 146.3)
    )
    assert var_0 == 0
    var_44 = set
    with pytest.raises(ValueError):
        calc_.total_score(att=-1527, lab=var_0, quiz1=var_44, quiz2=var_0, exam=var_44)


def test_16():
    var_0 = calc_.scholarship(
        gpa_val=2, credits=True, has_violation=complex(1375.8812, 146.3)
    )
    assert var_0 == 0
    var_40 = object
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=-109.63, quiz1=var_0, quiz2=(), exam=var_40)


def test_17():
    var_0 = calc_.scholarship(gpa_val=False, credits=3.4, has_violation=set())
    assert var_0 == 0


def test_18():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=1476.3, has_violation=None)
    assert var_0 == 100
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=var_0,
            quiz1=71,
            quiz2=b"\x9c\x88#\xe6\xb9\x11b\x02\xd5d\x91`\xb0\xa9t\x10rU",
            exam=var_0,
        )


def test_19():
    var_0 = calc_.scholarship(gpa_val=True, credits=80, has_violation=None)
    assert var_0 == 0
    var_51 = 1476.35
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_0, quiz1=var_0, quiz2=var_51, exam=int)


def test_20():
    var_0 = calc_.scholarship(gpa_val=True, credits=80, has_violation=None)
    assert var_0 == 0
    var_51 = -573.75356420458
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_0, quiz1=var_0, quiz2=var_51, exam=int)


def test_21():
    var_0 = calc_.scholarship(gpa_val=3, credits=1885, has_violation=0)
    assert var_0 == 50


def test_22():
    var_0 = True
    var_66 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=True, quiz2=var_0, exam=var_0
    )
    assert var_66 == 5
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=1348.32)


def test_23():
    var_0 = calc_.scholarship(gpa_val=3, credits=1885, has_violation=0)
    assert var_0 == 50
    var_69 = lambda *args, **kwargs: []
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_0, quiz1=var_0, quiz2=var_69, exam=var_69)


def test_24():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=1476.3, has_violation=None)
    assert var_0 == 100
