import pytest
from solution import order_type

CASES = [([[['ab', 'cdef', 'g'], ['hi', 'jk', 'lmnopq'], ['rst', 'uv', 'wx'], ['yz']]], 'Decreasing'), ([[[1, 2, 3, 4], [5, 6, 7], [8, 9]]], 'Decreasing'), ([['pippi']], 'Constant')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_order_type(args, expected):
    assert order_type(*args) == expected
