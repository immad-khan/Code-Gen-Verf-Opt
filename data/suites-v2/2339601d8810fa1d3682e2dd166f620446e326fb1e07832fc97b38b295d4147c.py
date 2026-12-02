import pytest
from solution import get_mixed_num

CASES = [(['75/10'], '7 5/10'), (['13/5'], '2 3/5'), (['18/11'], '1 7/11')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_get_mixed_num(args, expected):
    assert get_mixed_num(*args) == expected
