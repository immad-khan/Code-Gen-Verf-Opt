import pytest
from solution import count_positives_sum_negatives

CASES = [([[1]], [1, 0]), ([[]], []), ([[0, 0, 0, 0, 0, 0, 0, 0, 0]], [0, 0])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_count_positives_sum_negatives(args, expected):
    assert count_positives_sum_negatives(*args) == expected
