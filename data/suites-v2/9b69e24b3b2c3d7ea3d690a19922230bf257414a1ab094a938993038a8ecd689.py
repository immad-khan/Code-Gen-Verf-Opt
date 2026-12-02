import pytest
from solution import is_in_middle

CASES = [(['abcabcabcabc'], False), (['AabcBBB'], False), (['abc'], True)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_is_in_middle(args, expected):
    assert is_in_middle(*args) == expected
