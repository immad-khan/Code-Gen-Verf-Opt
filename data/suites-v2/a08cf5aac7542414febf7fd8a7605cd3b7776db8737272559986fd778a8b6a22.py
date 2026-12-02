import pytest
from solution import penultimate

CASES = [(['hello'], 'l'), ([[1, 2, 3, 4]], 3)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_penultimate(args, expected):
    assert penultimate(*args) == expected
