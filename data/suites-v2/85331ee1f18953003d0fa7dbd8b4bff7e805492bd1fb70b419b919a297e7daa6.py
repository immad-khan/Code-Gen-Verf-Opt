import pytest
from solution import high

CASES = [(['take two bintang and a dance please'], 'bintang'), (['man i need a taxi up to ubud'], 'taxi'), (['take me to semynak'], 'semynak')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_high(args, expected):
    assert high(*args) == expected
