import pytest
from solution import sxore

CASES = [([50], 51), ([1], 1), ([2], 3)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_sxore(args, expected):
    assert sxore(*args) == expected
