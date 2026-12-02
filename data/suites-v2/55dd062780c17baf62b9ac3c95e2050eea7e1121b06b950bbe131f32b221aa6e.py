import pytest
from solution import to_freud

CASES = [(['test'], 'sex'), (['This is a longer test'], 'sex sex sex sex sex'), (['This is a test'], 'sex sex sex sex')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_to_freud(args, expected):
    assert to_freud(*args) == expected
