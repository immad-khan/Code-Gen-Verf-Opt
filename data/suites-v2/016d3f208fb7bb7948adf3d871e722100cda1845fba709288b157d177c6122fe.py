import pytest
from solution import press_button

CASES = [([1], 1), ([3], 7), ([10], 175)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_press_button(args, expected):
    assert press_button(*args) == expected
