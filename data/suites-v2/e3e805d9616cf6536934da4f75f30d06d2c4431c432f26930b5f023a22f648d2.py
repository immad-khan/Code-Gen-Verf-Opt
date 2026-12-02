import pytest
from solution import people_with_age_drink

CASES = [([14], 'drink coke'), ([13], 'drink toddy'), ([21], 'drink whisky')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_people_with_age_drink(args, expected):
    assert people_with_age_drink(*args) == expected
