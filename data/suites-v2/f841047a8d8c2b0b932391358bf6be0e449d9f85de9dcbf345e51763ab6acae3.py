import pytest
from solution import expression_out

CASES = [(['2 - 10'], 'Two Minus Ten'), (['5 = 5'], 'Five Equals Five'), (['6 ** 9'], 'Six To The Power Of Nine')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_expression_out(args, expected):
    assert expression_out(*args) == expected
