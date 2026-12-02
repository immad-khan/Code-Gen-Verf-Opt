import pytest
from solution import cooking_time

CASES = [(['83W', 61, 80, '26W'], '199 minutes 0 seconds'), (['38W', 95, 22, '12W'], '302 minutes 0 seconds'), (['21W', 64, 88, '25W'], '55 minutes 0 seconds')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_cooking_time(args, expected):
    assert cooking_time(*args) == expected
