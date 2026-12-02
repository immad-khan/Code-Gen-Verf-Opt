import pytest
from solution import sum_nested

CASES = [([[1, 2, 3, 4]], 10), ([[[1], []]], 1), ([[1, [1], [1, [1]], [1, [1], [1, [1]]]]], 8)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_sum_nested(args, expected):
    assert sum_nested(*args) == expected
