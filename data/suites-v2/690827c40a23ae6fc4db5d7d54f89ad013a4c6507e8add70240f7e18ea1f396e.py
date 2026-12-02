import pytest
from solution import generate_integers

CASES = [([2, 5], [2, 3, 4, 5])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_generate_integers(args, expected):
    assert generate_integers(*args) == expected
