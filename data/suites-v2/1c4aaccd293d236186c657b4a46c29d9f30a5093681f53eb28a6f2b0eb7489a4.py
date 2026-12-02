import pytest
from solution import compare

CASES = [(['ZzZz', 'ffPFF'], True), (['gf', 'FG'], True), (['AD', 'DD'], False)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_compare(args, expected):
    assert compare(*args) == expected
