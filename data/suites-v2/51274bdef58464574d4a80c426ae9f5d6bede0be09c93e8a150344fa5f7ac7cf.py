import pytest
from solution import DNA_strand

CASES = [(['AAAA'], 'TTTT'), (['AAGG'], 'TTCC'), (['ATTGC'], 'TAACG')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_DNA_strand(args, expected):
    assert DNA_strand(*args) == expected
