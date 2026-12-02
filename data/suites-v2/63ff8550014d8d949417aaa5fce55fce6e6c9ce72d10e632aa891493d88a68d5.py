import pytest
from solution import create_array

CASES = [([10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]), ([1], [1]), ([4], [1, 2, 3, 4])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_create_array(args, expected):
    assert create_array(*args) == expected
