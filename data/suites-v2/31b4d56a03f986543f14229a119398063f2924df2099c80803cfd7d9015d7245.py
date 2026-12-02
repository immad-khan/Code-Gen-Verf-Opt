import pytest
from solution import find_longest

CASES = [(['())((('], 2), (['((()'], 2), ([')()('], 2)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_find_longest(args, expected):
    assert find_longest(*args) == expected
