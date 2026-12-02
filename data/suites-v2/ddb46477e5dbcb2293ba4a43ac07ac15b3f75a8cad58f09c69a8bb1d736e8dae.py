import pytest
from solution import f

CASES = [([2], [1, 2, 4, 7]), ([10], [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2047]), ([0], [1, 1])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_f(args, expected):
    assert f(*args) == expected
