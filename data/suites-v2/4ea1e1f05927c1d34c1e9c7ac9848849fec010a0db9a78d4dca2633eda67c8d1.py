import pytest
from solution import search_substr

CASES = [(['aaabbbaaa', 'bb', False], 1), (['aa_bb_cc_dd_bb_e', 'bb'], 2), (['', 'a'], 0)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_search_substr(args, expected):
    assert search_substr(*args) == expected
