import pytest
from solution import range_parser

CASES = [(['1-10,14, 20-25:2'], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 14, 20, 22, 24]), (['5-10'], [5, 6, 7, 8, 9, 10]), (['1-10:5'], [1, 6])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_range_parser(args, expected):
    assert range_parser(*args) == expected
