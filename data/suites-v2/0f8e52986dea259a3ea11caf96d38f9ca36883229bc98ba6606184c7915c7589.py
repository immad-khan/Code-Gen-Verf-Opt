import pytest
from solution import solve

CASES = [(['codingIsFun', 2, 100], 'conuFsIgnid'), (['codewars', 1, 5], 'cawedors'), (['FunctionalProgramming', 2, 15], 'FuargorPlanoitcnmming')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_solve(args, expected):
    assert solve(*args) == expected
