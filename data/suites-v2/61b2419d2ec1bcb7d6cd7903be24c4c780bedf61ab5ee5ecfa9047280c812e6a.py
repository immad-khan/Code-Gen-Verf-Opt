import pytest
from solution import save

CASES = [([[11, 13, 15, 17, 19], 8], 0), ([[4, 4, 4, 3, 3], 11], 2), ([[4, 4, 4, 3, 3], 12], 3)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_save(args, expected):
    assert save(*args) == expected
