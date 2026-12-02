import pytest
from solution import transpose

CASES = [([[[0, 1]]], [[0], [1]]), ([[[1], [2], [3], [4], [5], [6]]], [[1, 2, 3, 4, 5, 6]]), ([[['a', 'b', 'c'], ['d', 'e', 'f']]], [['a', 'd'], ['b', 'e'], ['c', 'f']])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_transpose(args, expected):
    assert transpose(*args) == expected
