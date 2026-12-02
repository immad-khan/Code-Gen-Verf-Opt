import pytest
from solution import longest_palindrome

CASES = [(['$aaabbbccddd_!jJpqlQx_.///yYabababhii_'], 25), ([''], 0), (['xyz__a_/b0110//a_zyx'], 13)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_longest_palindrome(args, expected):
    assert longest_palindrome(*args) == expected
