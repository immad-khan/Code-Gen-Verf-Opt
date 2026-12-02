import pytest
from solution import prime_product

CASES = [([1], 0), ([20], 91), ([10], 25)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_prime_product(args, expected):
    assert prime_product(*args) == expected
