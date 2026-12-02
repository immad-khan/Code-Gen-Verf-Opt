import pytest
from solution import array_plus_array

CASES = [([[1, 2, 3], [4, 5, 6]], 21), ([[0, 0, 0], [4, 5, 6]], 15), ([[100, 200, 300], [400, 500, 600]], 2100)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_array_plus_array(args, expected):
    assert array_plus_array(*args) == expected
