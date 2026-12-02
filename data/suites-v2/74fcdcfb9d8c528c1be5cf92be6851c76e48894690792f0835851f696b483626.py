import pytest
from solution import find

CASES = [([1000, 2000], 1987), ([5200, 500], 5288), ([3000, 1000], 3388)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_find(args, expected):
    assert find(*args) == expected
