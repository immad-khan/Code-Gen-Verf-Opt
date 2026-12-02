import pytest
from solution import reverse_fun

CASES = [(['012'], '201'), (['Hello'], 'oHlel'), (['012345'], '504132')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_reverse_fun(args, expected):
    assert reverse_fun(*args) == expected
