import pytest
from solution import simplify

CASES = [([80008], '8*10000+8'), ([9090], '9*1000+9*10'), ([90000], '9*10000')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_simplify(args, expected):
    assert simplify(*args) == expected
