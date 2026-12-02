import pytest
from solution import oddity

CASES = [([27], 'even'), ([16], 'odd'), ([121], 'odd')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_oddity(args, expected):
    assert oddity(*args) == expected
