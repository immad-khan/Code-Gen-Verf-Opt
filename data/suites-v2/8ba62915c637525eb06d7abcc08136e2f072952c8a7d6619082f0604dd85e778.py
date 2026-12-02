import pytest
from solution import movie

CASES = [([0, 10, 0.95], 2), ([2500, 20, 0.9], 135), ([500, 15, 0.9], 43)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_movie(args, expected):
    assert movie(*args) == expected
