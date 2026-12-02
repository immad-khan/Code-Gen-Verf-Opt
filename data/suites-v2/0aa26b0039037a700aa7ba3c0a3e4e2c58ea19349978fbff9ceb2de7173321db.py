import pytest
from solution import sum_circles

CASES = [([5, 6, 7, 8, 9, 10, 105083, 48839, 4853, 28, 483], 'We have this much circle: 10564760498'), ([13.58, 14.9, 56.99, 107.321], 'We have this much circle: 11916'), ([48, 7, 8, 9, 10], 'We have this much circle: 2040')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_sum_circles(args, expected):
    assert sum_circles(*args) == expected
