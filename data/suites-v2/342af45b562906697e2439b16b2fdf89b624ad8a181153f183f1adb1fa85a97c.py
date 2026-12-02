import pytest
from solution import switch_it_up

CASES = [([1], 'One'), ([6], 'Six'), ([9], 'Nine')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_switch_it_up(args, expected):
    assert switch_it_up(*args) == expected
