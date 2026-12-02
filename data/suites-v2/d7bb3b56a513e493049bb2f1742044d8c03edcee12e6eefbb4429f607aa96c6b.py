import pytest
from solution import est_subsets

CASES = [([[1, 2, 3, 4]], 15), ([['a', 'b', 'c', 'd', 'd']], 15)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_est_subsets(args, expected):
    assert est_subsets(*args) == expected
