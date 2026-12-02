import pytest
from solution import meeting_time

CASES = [([0, 0, 7], '0.00'), ([12, 15, 5], '60.00'), ([0, -18, 14], '18.00')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_meeting_time(args, expected):
    assert meeting_time(*args) == expected
