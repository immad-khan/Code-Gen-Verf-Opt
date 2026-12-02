import pytest
from solution import howmuch

CASES = [([20000, 20100], [['M: 20008', 'B: 2858', 'C: 2223'], ['M: 20071', 'B: 2867', 'C: 2230']]), ([2950, 2950], []), ([1000, 1100], [['M: 1045', 'B: 149', 'C: 116']])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_howmuch(args, expected):
    assert howmuch(*args) == expected
