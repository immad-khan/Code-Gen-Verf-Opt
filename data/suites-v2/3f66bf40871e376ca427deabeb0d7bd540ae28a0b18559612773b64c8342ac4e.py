import pytest
from solution import capitalize

CASES = [(['indexinglessons', [0]], 'Indexinglessons'), (['abcdef', [1, 2, 5, 100]], 'aBCdeF'), (['abcdef', [1, 2, 5]], 'aBCdeF')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_capitalize(args, expected):
    assert capitalize(*args) == expected
