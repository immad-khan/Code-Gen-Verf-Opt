import pytest
from solution import is_onion_array

CASES = [([[1, 1, 15, 10, -1]], False), ([[6, 0, 4]], True)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_is_onion_array(args, expected):
    assert is_onion_array(*args) == expected
