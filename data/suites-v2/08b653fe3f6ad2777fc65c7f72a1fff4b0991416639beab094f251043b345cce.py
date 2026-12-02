import pytest
from solution import elections_winners

CASES = [([[1, 1, 1, 1], 1], 4), ([[5, 1, 3, 4, 1], 0], 1), ([[2, 3, 5, 2], 3], 2)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_elections_winners(args, expected):
    assert elections_winners(*args) == expected
