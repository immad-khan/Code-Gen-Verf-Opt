import pytest
from solution import sum_dig_pow

CASES = [([10, 100], [89]), ([10, 89], [89]), ([10, 150], [89, 135])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_sum_dig_pow(args, expected):
    assert sum_dig_pow(*args) == expected
