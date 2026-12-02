import pytest
from solution import dating_range

CASES = [([10], '9-11'), ([33], '23-52'), ([12], '10-13')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_dating_range(args, expected):
    assert dating_range(*args) == expected
