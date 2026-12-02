import pytest
from solution import special_number

CASES = [([32], 'Special!!'), ([2], 'Special!!'), ([7], 'NOT!!')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_special_number(args, expected):
    assert special_number(*args) == expected
