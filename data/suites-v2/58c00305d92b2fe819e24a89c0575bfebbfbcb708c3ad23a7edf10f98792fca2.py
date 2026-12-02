import pytest
from solution import get_section_id

CASES = [([1600, [300, 200, 400, 600, 100]], -1), ([299, [300, 200, 400, 600, 100]], 0), ([1, [300, 200, 400, 600, 100]], 0)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_get_section_id(args, expected):
    assert get_section_id(*args) == expected
