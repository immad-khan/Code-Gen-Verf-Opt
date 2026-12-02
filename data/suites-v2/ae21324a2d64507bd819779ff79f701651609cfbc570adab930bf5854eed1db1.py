import pytest
from solution import proc_seq

CASES = [([230, 15, 8], [4, 218, 358, 1152]), ([22, 22, 22, 22], [1, 2222]), ([23, 17, 89], [8, 218, 379, 2388])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_proc_seq(args, expected):
    assert proc_seq(*args) == expected
