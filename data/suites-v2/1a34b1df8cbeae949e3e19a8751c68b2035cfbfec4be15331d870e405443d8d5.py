import pytest
from solution import encode

CASES = [(['This is an encoding test.'], 'Th3s 3s 1n 2nc4d3ng t2st.'), (['How are you today?'], 'H4w 1r2 y45 t4d1y?'), (['hello'], 'h2ll4')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_encode(args, expected):
    assert encode(*args) == expected
