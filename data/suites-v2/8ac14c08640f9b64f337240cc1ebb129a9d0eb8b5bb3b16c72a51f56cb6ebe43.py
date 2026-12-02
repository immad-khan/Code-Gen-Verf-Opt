import pytest
from solution import scf

CASES = [([[200, 30, 18, 8, 64, 34]], 2), ([[133, 147, 427, 266]], 7), ([[21, 45, 51, 27, 33]], 3)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_scf(args, expected):
    assert scf(*args) == expected
