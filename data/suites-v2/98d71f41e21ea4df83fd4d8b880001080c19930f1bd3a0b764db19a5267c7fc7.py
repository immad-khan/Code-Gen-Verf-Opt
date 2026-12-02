import pytest
from solution import decompose_single_strand

CASES = [(['AGGTGACACCGCAAGCCTTATATTAGC'], 'Frame 1: AGG TGA CAC CGC AAG CCT TAT ATT AGC\nFrame 2: A GGT GAC ACC GCA AGC CTT ATA TTA GC\nFrame 3: AG GTG ACA CCG CAA GCC TTA TAT TAG C')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_decompose_single_strand(args, expected):
    assert decompose_single_strand(*args) == expected
