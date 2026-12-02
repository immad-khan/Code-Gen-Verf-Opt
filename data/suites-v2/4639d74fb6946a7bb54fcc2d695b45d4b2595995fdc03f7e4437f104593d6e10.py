import pytest
from solution import get_percentage

CASES = [([256, 500], '51%'), ([259], '25%'), ([0], 'No e-mails sent')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_get_percentage(args, expected):
    assert get_percentage(*args) == expected
