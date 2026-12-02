import pytest
from solution import solve

CASES = [([[1, 2, 3, 0, 5, 0, 1, 6, 8, 8, 6, 9, 1]], [1, 1, 1, 0, 0, 6, 6, 8, 8, 2, 3, 5, 9]), ([[4, 9, 5, 0, 7, 3, 8, 4, 9, 0]], [0, 0, 4, 4, 9, 9, 3, 5, 7, 8]), ([[4, 4, 2, 5, 1, 1, 3, 3, 2, 8]], [1, 1, 2, 2, 3, 3, 4, 4, 5, 8])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_solve(args, expected):
    assert solve(*args) == expected
