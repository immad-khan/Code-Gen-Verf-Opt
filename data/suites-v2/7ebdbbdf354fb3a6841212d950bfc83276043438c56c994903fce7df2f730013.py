import pytest
from solution import close_compare

CASES = [([4, 5], -1), ([5, 5], 0), ([1.99, 5, 3], -1)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_close_compare(args, expected):
    assert close_compare(*args) == expected
