import pytest
from solution import unflatten

CASES = [([[1, 1, 1, 1]], [1, 1, 1, 1]), ([[99, 1, 1, 1]], [[99, 1, 1, 1]]), ([[3, 1, 1, 3, 1, 1]], [[3, 1, 1], [3, 1, 1]])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_unflatten(args, expected):
    assert unflatten(*args) == expected
