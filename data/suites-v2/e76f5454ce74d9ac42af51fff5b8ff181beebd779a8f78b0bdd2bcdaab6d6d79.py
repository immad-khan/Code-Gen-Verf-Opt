import pytest
from solution import elevator

CASES = [([1, 1, 0], 'right'), ([2, 1, 1], 'right'), ([1, 0, 0], 'right')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_elevator(args, expected):
    assert elevator(*args) == expected
