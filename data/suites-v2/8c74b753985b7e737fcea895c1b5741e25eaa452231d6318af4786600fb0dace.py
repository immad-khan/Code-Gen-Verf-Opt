import pytest
from solution import validate_ean

CASES = [(['9783815820864'], False), (['9783827317100'], True), (['9783815820865'], True)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_validate_ean(args, expected):
    assert validate_ean(*args) == expected
