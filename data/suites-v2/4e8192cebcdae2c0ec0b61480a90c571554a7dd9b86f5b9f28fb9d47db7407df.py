import pytest
from solution import outcome

CASES = [([2, 6, 7], 6), ([2, 6, 5], 4), ([3, 6, 15], 10)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_outcome(args, expected):
    assert outcome(*args) == expected
