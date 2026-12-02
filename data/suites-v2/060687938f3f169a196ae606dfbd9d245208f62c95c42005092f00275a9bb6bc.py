import pytest
from solution import reverse_fizzbuzz

CASES = [(['Fizz 688 689 FizzBuzz'], [687, 688, 689, 690]), (['Fizz'], [3]), (['FizzBuzz'], [15])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_reverse_fizzbuzz(args, expected):
    assert reverse_fizzbuzz(*args) == expected
