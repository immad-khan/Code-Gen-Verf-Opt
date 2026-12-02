import pytest
from solution import you_are_a_cube

CASES = [([99], False), ([1], True), ([2], False)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_you_are_a_cube(args, expected):
    assert you_are_a_cube(*args) == expected
