import pytest
from solution import length_of_sequence

CASES = [([[-7, 3, -7, -7, 2, 1], -7], 0), ([[1], 1], 0), ([[-7, 3, -7, -7, 2, -7], -7], 0)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_length_of_sequence(args, expected):
    assert length_of_sequence(*args) == expected
