import pytest
from solution import braces_status

CASES = [(['[()]]'], False), (['[()]{('], False), (['[()]'], True)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_braces_status(args, expected):
    assert braces_status(*args) == expected
