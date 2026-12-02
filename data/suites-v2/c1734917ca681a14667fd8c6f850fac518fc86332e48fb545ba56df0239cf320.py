import pytest
from solution import get_neighbourhood

CASES = [(['von_neumann', [[]], [0, 0]], []), (['moore', [[]], [0, 0]], []), (['moore', [[], [], []], [0, 0]], [])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_get_neighbourhood(args, expected):
    assert get_neighbourhood(*args) == expected
