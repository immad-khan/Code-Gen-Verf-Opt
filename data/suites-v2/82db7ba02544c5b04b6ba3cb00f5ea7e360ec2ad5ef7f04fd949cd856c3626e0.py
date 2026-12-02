import pytest
from solution import get_electron_configuration

CASES = [(['V'], 'V -> 1s2 2s2 2p6 3s2 3p6 3d3 4s2'), (['C'], 'C -> 1s2 2s2 2p2'), (['Cr'], 'Cr -> 1s2 2s2 2p6 3s2 3p6 3d5 4s1')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_get_electron_configuration(args, expected):
    assert get_electron_configuration(*args) == expected
