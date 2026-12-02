import pytest
from solution import case_id

CASES = [(['hello_World'], 'none'), (['good-Night'], 'none'), (['hello_to_the_world'], 'snake')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_case_id(args, expected):
    assert case_id(*args) == expected
