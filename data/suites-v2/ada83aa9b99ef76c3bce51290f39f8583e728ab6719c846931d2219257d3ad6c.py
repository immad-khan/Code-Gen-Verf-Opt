import pytest
from solution import frogify

CASES = [(['i am a frog.'], 'frog a am i.'), (['can you do it?'], 'it do you can?'), (['multisentence is good. is not it?'], 'good is multisentence. it not is?')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_frogify(args, expected):
    assert frogify(*args) == expected
