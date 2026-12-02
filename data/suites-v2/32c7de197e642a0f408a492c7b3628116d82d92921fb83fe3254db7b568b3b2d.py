import pytest
from solution import format_duration

CASES = [([132030240], '4 years, 68 days, 3 hours and 4 minutes'), ([1], '1 second'), ([253374061], '8 years, 12 days, 13 hours, 41 minutes and 1 second')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_format_duration(args, expected):
    assert format_duration(*args) == expected
