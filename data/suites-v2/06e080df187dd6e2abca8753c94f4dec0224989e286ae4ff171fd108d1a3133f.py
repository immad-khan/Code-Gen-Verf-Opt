import pytest
from solution import find_spec_partition

CASES = [([10, 4, 'min'], [7, 1, 1, 1]), ([10, 4, 'max'], [3, 3, 2, 2])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_find_spec_partition(args, expected):
    assert find_spec_partition(*args) == expected
