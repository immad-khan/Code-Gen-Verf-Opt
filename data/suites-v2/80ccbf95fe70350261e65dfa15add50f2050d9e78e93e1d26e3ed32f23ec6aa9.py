import pytest
from solution import elements_sum

CASES = [([[[3], [4, 6, 5, 3, 2], [9, 8, 7, 4]]], 15), ([[[3, 2], [4], []]], 0), ([[[3, 2, 1, 0], [4, 6, 5, 3, 2], []]], 7)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_elements_sum(args, expected):
    assert elements_sum(*args) == expected
