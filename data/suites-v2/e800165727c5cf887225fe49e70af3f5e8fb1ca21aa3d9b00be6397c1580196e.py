import pytest
from solution import combine

CASES = [([['a', 'b', 'c'], [1, 2, 3, 4, 5], [6, 7], [8]], ['a', 1, 6, 8, 'b', 2, 7, 'c', 3, 4, 5]), ([['a', 'b', 'c'], [1, 2, 3, 4, 5]], ['a', 1, 'b', 2, 'c', 3, 4, 5]), ([[{'a': 1}, {'b': 2}], [1, 2]], [{'a': 1}, 1, {'b': 2}, 2])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_combine(args, expected):
    assert combine(*args) == expected
