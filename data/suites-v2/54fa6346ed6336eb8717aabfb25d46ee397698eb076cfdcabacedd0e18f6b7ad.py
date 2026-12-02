import pytest
from solution import kooka_counter

CASES = [(['hahahahahahahaHaHa'], 2), (['hahahahahaHaHaHa'], 2), (['hahahahaha'], 1)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_kooka_counter(args, expected):
    assert kooka_counter(*args) == expected
