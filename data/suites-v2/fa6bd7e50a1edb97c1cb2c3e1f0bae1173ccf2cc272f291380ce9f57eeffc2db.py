import pytest
from solution import encode

CASES = [(['scout', 1939], [20, 12, 18, 30, 21]), (['masterpiece', 1939], [14, 10, 22, 29, 6, 27, 19, 18, 6, 12, 8])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_encode(args, expected):
    assert encode(*args) == expected
