import pytest
from solution import pair_zeros

CASES = [([[1]], [1]), ([[0]], [0]), ([[1, 0, 1, 0, 2, 0, 0]], [1, 0, 1, 2, 0])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_pair_zeros(args, expected):
    assert pair_zeros(*args) == expected
