import pytest
from solution import split_exp

CASES = [(['1010101'], ['1000000', '10000', '100', '1']), (['1.0000000000'], ['1']), (['1234567890.1234567890'], ['1000000000', '200000000', '30000000', '4000000', '500000', '60000', '7000', '800', '90', '.1', '.02', '.003', '.0004', '.00005', '.000006', '.0000007', '.00000008', '.000000009'])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_split_exp(args, expected):
    assert split_exp(*args) == expected
