import pytest
from solution import time

CASES = [([24, 10, 'Downstream 2'], 2), ([60, 45, 'Upstream 15'], 2), ([54, 28, 'Downstream 3'], 1.74)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_time(args, expected):
    assert time(*args) == expected
