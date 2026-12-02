import pytest
from solution import count_rect_triang

CASES = [([[[1, 2], [4, -1], [3, 3], [4, -1], [4, 1], [1, 1], [4, -1], [4, -1], [3, 3], [1, 2]]], 3), ([[[1, 2], [3, 3], [4, 1], [1, 1], [4, -1]]], 3)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_count_rect_triang(args, expected):
    assert count_rect_triang(*args) == expected
