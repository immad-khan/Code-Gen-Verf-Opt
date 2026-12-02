import pytest
from solution import binary_pyramid

CASES = [([1, 6], '101001101'), ([1, 1], '1'), ([21, 60], '1100000100010001010100')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_binary_pyramid(args, expected):
    assert binary_pyramid(*args) == expected
