import pytest
from solution import int32_to_ip

CASES = [([2149583361], '128.32.10.1'), ([2154959208], '128.114.17.104'), ([0], '0.0.0.0')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_int32_to_ip(args, expected):
    assert int32_to_ip(*args) == expected
