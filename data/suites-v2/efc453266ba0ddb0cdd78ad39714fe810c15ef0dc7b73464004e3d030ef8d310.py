import pytest
from solution import points

CASES = [(['44444'], 50), (['12345'], 20), (['22262'], 40)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_points(args, expected):
    assert points(*args) == expected
