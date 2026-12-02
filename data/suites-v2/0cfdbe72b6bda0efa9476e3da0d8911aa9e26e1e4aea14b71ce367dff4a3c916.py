import pytest
from solution import triangular_sum

CASES = [([5050], True), ([190], False), ([2080], True)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_triangular_sum(args, expected):
    assert triangular_sum(*args) == expected
