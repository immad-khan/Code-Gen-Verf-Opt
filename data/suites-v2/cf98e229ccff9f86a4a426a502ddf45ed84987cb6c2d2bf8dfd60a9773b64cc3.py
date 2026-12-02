import pytest
from solution import how_many_times

CASES = [([80, 15], 6), ([40, 15], 3), ([30, 10], 3)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_how_many_times(args, expected):
    assert how_many_times(*args) == expected
