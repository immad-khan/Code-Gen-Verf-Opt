import pytest
from solution import num_obj

CASES = [([[118, 117, 120]], [{'118': 'v'}, {'117': 'u'}, {'120': 'x'}]), ([[100, 100, 116, 105, 117, 121]], [{'100': 'd'}, {'100': 'd'}, {'116': 't'}, {'105': 'i'}, {'117': 'u'}, {'121': 'y'}]), ([[101, 121, 110, 113, 113, 103]], [{'101': 'e'}, {'121': 'y'}, {'110': 'n'}, {'113': 'q'}, {'113': 'q'}, {'103': 'g'}])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_num_obj(args, expected):
    assert num_obj(*args) == expected
