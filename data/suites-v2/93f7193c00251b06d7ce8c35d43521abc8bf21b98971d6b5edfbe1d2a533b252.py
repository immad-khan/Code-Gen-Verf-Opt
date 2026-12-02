import pytest
from solution import get_free_urinals

CASES = [(['00000'], 3), (['0000'], 2), (['1011000001'], -1)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_get_free_urinals(args, expected):
    assert get_free_urinals(*args) == expected
