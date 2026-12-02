import pytest
from solution import solution

CASES = [([14], [4, 2, 0]), ([30], [8, 4, 1]), ([91415], [24377, 12188, 6094])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_solution(args, expected):
    assert solution(*args) == expected
