import pytest
from solution import hamming_distance

CASES = [([543, 634], 4), ([25, 87], 4), ([256, 302], 4)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_hamming_distance(args, expected):
    assert hamming_distance(*args) == expected
