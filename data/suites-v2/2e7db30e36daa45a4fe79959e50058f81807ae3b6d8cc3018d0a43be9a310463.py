import pytest
from solution import odd_or_even

CASES = [([[1023, 1, 2]], 'even'), ([[0, 1, 3]], 'even'), ([[0, 1, 2]], 'odd')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_odd_or_even(args, expected):
    assert odd_or_even(*args) == expected
