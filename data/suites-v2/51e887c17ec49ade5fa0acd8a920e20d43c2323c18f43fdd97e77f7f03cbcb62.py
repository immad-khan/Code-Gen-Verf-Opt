import pytest
from solution import string_suffix

CASES = [(['apple'], 5), (['pippi'], 8), (['mnsomn'], 8)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_string_suffix(args, expected):
    assert string_suffix(*args) == expected
