import pytest
from solution import ellipse_contains_point

CASES = [([{'x': 0, 'y': 0}, {'x': 0, 'y': 0}, 2, {'x': 1, 'y': 1}], False), ([{'x': 0, 'y': 0}, {'x': 0, 'y': 0}, 2, {'x': 0, 'y': 0}], True)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_ellipse_contains_point(args, expected):
    assert ellipse_contains_point(*args) == expected
