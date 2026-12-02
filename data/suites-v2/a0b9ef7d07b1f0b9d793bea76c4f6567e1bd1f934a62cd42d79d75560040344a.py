import pytest
from solution import is_prime

CASES = [([25], False), ([0], False), ([573], False)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_is_prime(args, expected):
    assert is_prime(*args) == expected
