import pytest
from solution import string_color

CASES = [(['CodeWars'], '182892'), ([''], None), (['John Doe'], 'C70033')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_string_color(args, expected):
    assert string_color(*args) == expected
