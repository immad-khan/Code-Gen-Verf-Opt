import pytest
from solution import first_non_repeating_letter

CASES = [(['stress'], 't'), (['aa'], ''), (["Go hang a salami, I'm a lasagna hog!"], ',')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_first_non_repeating_letter(args, expected):
    assert first_non_repeating_letter(*args) == expected
