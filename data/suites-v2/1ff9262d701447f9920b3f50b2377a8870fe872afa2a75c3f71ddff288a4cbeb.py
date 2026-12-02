import pytest
from solution import monty_hall

CASES = [([1, [1, 2, 2, 2, 3, 2, 1, 3, 1, 3]], 70), ([2, [2, 1, 2, 1, 2, 3, 1, 1, 2, 2, 3]], 55), ([3, [1, 1, 1, 2, 2, 3, 2, 2, 1, 3, 3, 2, 3, 1, 1, 2]], 75)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_monty_hall(args, expected):
    assert monty_hall(*args) == expected
