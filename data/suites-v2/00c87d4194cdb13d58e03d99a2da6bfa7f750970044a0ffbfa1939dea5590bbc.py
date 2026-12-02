import pytest
from solution import even_or_odd

CASES = [([-123], 'Odd'), ([74156741], 'Odd'), ([78], 'Even')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_even_or_odd(args, expected):
    assert even_or_odd(*args) == expected
