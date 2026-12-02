import pytest
from solution import number

CASES = [([['', '', '', '', '']], ['1: ', '2: ', '3: ', '4: ', '5: ']), ([['', 'b', '', '', '']], ['1: ', '2: b', '3: ', '4: ', '5: ']), ([[]], [])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_number(args, expected):
    assert number(*args) == expected
