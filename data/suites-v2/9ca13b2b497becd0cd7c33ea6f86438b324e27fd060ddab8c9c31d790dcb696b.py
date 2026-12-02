import pytest
from solution import black_or_white_key

CASES = [([42], 'white'), ([5], 'black'), ([100], 'black')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_black_or_white_key(args, expected):
    assert black_or_white_key(*args) == expected
