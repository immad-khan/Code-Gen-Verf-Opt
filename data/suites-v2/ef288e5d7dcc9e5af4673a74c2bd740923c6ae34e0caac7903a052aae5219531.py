import pytest
from solution import get_grade

CASES = [([65, 70, 59], 'D'), ([82, 85, 87], 'B'), ([58, 59, 60], 'F')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_get_grade(args, expected):
    assert get_grade(*args) == expected
