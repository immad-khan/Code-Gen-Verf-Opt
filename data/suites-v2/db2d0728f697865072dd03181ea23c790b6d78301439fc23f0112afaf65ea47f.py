import pytest
from solution import archers_ready

CASES = [([[1, 2, 3, 4, 5, 6, 7, 8]], False), ([[1, 2, 3, 4]], False), ([[5, 6, 7, 4]], False)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_archers_ready(args, expected):
    assert archers_ready(*args) == expected
