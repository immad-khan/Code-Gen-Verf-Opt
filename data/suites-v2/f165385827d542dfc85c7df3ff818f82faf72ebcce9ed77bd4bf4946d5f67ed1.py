import pytest
from solution import basic_op

CASES = [(['-', 15, 18], -3), (['*', 5, 5], 25), (['+', 4, 7], 11)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_basic_op(args, expected):
    assert basic_op(*args) == expected
