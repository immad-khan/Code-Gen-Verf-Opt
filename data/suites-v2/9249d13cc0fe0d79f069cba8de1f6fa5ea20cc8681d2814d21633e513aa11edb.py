import pytest
from solution import rectangles

CASES = [([0, 1], 0), ([3, 3], 9), ([100, 100], 24502500)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_rectangles(args, expected):
    assert rectangles(*args) == expected
