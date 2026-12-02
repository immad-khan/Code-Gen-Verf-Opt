import pytest
from solution import consonant_count

CASES = [(['helLo world'], 7), (['h^$&^#$&^elLo world'], 7), (['aaaaa'], 0)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_consonant_count(args, expected):
    assert consonant_count(*args) == expected
