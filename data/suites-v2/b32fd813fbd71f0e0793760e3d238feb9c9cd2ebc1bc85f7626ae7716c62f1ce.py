import pytest
from solution import last_fib_digit

CASES = [([4003], 7), ([302], 1), ([600005], 5)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_last_fib_digit(args, expected):
    assert last_fib_digit(*args) == expected
