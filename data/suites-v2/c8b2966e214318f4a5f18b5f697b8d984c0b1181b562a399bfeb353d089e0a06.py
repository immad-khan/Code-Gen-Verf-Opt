import pytest
from solution import textin

CASES = [(['I love to text'], 'I love 2 text'), (['BECAUSE I WANT TO'], 'BECAUSE I WANT 2'), (['see you tomorrow'], 'see you 2morrow')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_textin(args, expected):
    assert textin(*args) == expected
