import pytest
from solution import convergence

CASES = [([3], 5), ([500], 29), ([5], 6)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_convergence(args, expected):
    assert convergence(*args) == expected
