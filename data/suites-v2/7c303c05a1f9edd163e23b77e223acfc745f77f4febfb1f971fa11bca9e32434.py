import pytest
from solution import show_me

CASES = [(['-Jean-Luc'], False), (['Meme Gertrude'], False), (['Jean-Eluard'], True)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_show_me(args, expected):
    assert show_me(*args) == expected
