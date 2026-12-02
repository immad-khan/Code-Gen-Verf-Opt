import pytest
from solution import doubles

CASES = [(['qqqqqqnpppgooooonpppppqmmmmmc'], 'npgonpqmc'), (['vvvvvoiiiiin'], 'voin'), (['jjjfzzzzzzsddgrrrrru'], 'jfsgru')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_doubles(args, expected):
    assert doubles(*args) == expected
