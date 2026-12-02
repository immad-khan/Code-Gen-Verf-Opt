import pytest
from solution import solve

CASES = [([[1, 'a', 17, 8, 'e', 3, 'i', 12, 1]], -2), ([[5, 15, 16, 10, 6, 4, 16, 't', 13, 'n', 14, 'k', 'n', 0, 'q', 'd', 7, 9]], 2), ([[0, 15, 'z', 16, 'm', 13, 14, 'c', 9, 10, 13, 'u', 4, 3]], 0)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_solve(args, expected):
    assert solve(*args) == expected
