import pytest
from solution import array_conversion

CASES = [([[1, 2, 3, 4, 5, 6, 7, 8]], 186), ([[3, 3, 5, 5]], 60), ([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 64)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_array_conversion(args, expected):
    assert array_conversion(*args) == expected
