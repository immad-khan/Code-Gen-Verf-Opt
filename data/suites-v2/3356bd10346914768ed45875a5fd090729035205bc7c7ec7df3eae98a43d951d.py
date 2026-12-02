import pytest
from solution import reverse

CASES = [(['bookkeeper'], 'bOOKKEEper'), (['WWW'], 'www'), (['HELLO WORLD'], 'HEllO WORLD')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_reverse(args, expected):
    assert reverse(*args) == expected
