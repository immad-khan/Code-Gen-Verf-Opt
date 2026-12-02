import pytest
from solution import HQ9

CASES = [(['H'], 'Hello World!'), (['Q'], 'Q'), (['X'], None)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_HQ9(args, expected):
    assert HQ9(*args) == expected
