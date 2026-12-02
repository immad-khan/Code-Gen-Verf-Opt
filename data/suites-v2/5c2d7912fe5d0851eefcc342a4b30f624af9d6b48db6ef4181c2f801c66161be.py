import pytest
from solution import trigrams

CASES = [(['the quick red'], 'the he_ e_q _qu qui uic ick ck_ k_r _re red'), (['Hi'], '')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_trigrams(args, expected):
    assert trigrams(*args) == expected
