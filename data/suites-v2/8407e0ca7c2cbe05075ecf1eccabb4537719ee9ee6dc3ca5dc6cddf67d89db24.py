import pytest
from solution import create_anagram

CASES = [(['AAAAAAAAAAAAAAAAAAAAAAAAAAAAAB', 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAC'], 1), (['OVGHK', 'RPGUC'], 4), (['AABAA', 'BBAAA'], 1)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_create_anagram(args, expected):
    assert create_anagram(*args) == expected
