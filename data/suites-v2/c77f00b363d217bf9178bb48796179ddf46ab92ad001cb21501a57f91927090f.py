import pytest
from solution import to_nato

CASES = [(['Did not see that coming'], 'Delta India Delta November Oscar Tango Sierra Echo Echo Tango Hotel Alfa Tango Charlie Oscar Mike India November Golf'), (['If you can read'], 'India Foxtrot Yankee Oscar Uniform Charlie Alfa November Romeo Echo Alfa Delta')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_to_nato(args, expected):
    assert to_nato(*args) == expected
