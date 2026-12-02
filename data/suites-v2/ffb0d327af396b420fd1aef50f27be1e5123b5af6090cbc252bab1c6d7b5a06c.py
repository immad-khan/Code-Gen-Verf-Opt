import pytest
from solution import solution

CASES = [(['abcdeb', 'b'], 2), (['abcdeb', 'a'], 1), (['abcdefdvbhibjkb', 'b'], 4)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_solution(args, expected):
    assert solution(*args) == expected
