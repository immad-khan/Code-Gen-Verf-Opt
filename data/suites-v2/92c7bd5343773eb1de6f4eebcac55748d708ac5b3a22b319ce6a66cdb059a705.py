import pytest
from solution import corrections

CASES = [([-2], '-2 is equal to or less than zero.'), ([8], '8 is more than zero.'), ([-1], '-1 is equal to or less than zero.')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_corrections(args, expected):
    assert corrections(*args) == expected
