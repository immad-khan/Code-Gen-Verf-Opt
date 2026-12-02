import pytest
from solution import gap

CASES = [([9], 2)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_gap(args, expected):
    assert gap(*args) == expected
