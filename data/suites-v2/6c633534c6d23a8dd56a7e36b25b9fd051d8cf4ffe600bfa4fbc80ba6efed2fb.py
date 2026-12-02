import pytest
from solution import contamination

CASES = [(['//case', ' '], '      '), (['abc', ''], ''), (['', 'z'], '')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_contamination(args, expected):
    assert contamination(*args) == expected
