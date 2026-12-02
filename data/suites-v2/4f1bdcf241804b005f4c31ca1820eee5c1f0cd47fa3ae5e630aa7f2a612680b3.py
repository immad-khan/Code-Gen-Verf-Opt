import pytest
from solution import string_to_array

CASES = [(['Robin Singh'], ['Robin', 'Singh']), (['CodeWars'], ['CodeWars']), (['I love arrays they are my favorite'], ['I', 'love', 'arrays', 'they', 'are', 'my', 'favorite'])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_string_to_array(args, expected):
    assert string_to_array(*args) == expected
