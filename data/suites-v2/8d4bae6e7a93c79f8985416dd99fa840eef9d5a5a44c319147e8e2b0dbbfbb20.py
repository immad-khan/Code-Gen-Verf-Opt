import pytest
from solution import series_slices

CASES = [(['01234', 1], [[0], [1], [2], [3], [4]]), (['01234', 5], [[0, 1, 2, 3, 4]]), (['01234', 3], [[0, 1, 2], [1, 2, 3], [2, 3, 4]])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_series_slices(args, expected):
    assert series_slices(*args) == expected
