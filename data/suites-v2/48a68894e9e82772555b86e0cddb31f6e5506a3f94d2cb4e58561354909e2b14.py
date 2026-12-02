import pytest
from solution import date_correct

CASES = [(['01112016'], None), (['40.06.2015'], '10.07.2015'), (['33.13.2014'], '02.02.2015')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_date_correct(args, expected):
    assert date_correct(*args) == expected
