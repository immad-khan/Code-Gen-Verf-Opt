import pytest
from solution import chameleon

CASES = [([[33, 0, 35], 2], 33), ([[34, 32, 35], 0], 35), ([[0, 1, 0], 2], -1)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_chameleon(args, expected):
    assert chameleon(*args) == expected
