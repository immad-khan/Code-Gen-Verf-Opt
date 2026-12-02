import pytest
from solution import read_out

CASES = [([['Marvelous', 'Excellent', 'Gifted']], 'MEG'), ([['Jolly', 'Amazing', 'Courteous', 'Keen']], 'JACK')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_read_out(args, expected):
    assert read_out(*args) == expected
