import pytest
from solution import to_underscore

CASES = [(['TestController'], 'test_controller'), (['My3CodeIs4TimesBetter'], 'my3_code_is4_times_better'), ([5], '5')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_to_underscore(args, expected):
    assert to_underscore(*args) == expected
