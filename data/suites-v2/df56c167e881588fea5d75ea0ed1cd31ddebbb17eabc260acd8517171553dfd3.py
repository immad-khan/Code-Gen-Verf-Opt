import pytest
from solution import lcm_cardinality

CASES = [([101101291], 5), ([25], 3), ([9801], 23)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_lcm_cardinality(args, expected):
    assert lcm_cardinality(*args) == expected
