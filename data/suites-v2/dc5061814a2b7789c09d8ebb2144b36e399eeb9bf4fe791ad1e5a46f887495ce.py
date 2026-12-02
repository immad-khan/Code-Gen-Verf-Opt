import pytest
from solution import max_ball

CASES = [([16], 5), ([14], 4), ([45], 13)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_max_ball(args, expected):
    assert max_ball(*args) == expected
