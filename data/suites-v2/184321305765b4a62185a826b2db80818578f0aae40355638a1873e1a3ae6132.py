import pytest
from solution import pattern

CASES = [([2], '2\n21'), ([5], '5\n54\n543\n5432\n54321'), ([-25], '')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_pattern(args, expected):
    assert pattern(*args) == expected
