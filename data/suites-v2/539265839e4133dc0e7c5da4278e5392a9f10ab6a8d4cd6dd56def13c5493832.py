import pytest
from solution import increment_string

CASES = [(['foo'], 'foo1'), (['foobar1'], 'foobar2'), (['foobar00999'], 'foobar01000')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_increment_string(args, expected):
    assert increment_string(*args) == expected
