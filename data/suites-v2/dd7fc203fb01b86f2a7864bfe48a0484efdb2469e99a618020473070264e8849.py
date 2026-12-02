import pytest
from solution import countzero

CASES = [(['E'], 0), (['abcdefghijklmnopqrstuvwxyz'], 8), (['0'], 1)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_countzero(args, expected):
    assert countzero(*args) == expected
