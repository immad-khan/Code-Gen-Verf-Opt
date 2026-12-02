import pytest
from solution import cal_n_bug

CASES = [([3, 20, 3], [1, 1, 1])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_cal_n_bug(args, expected):
    assert cal_n_bug(*args) == expected
