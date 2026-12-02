import pytest
from solution import crap

CASES = [([[['_', '_', '_', '_'], ['_', '_', '_', '@'], ['_', '_', '@', '_']], 2, 2], 'Clean'), ([[['_', '_', '_', '_'], ['_', '_', '_', '_'], ['_', '_', '_', '_']], 2, 2], 'Clean'), ([[['_', '_'], ['_', '@'], ['D', '_']], 2, 2], 'Dog!!')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_crap(args, expected):
    assert crap(*args) == expected
