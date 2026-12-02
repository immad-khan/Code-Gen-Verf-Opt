import pytest
from solution import how_much_coffee

CASES = [([['cw']], 1), ([[]], 0), ([['CW']], 2)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_how_much_coffee(args, expected):
    assert how_much_coffee(*args) == expected
