import pytest
from solution import button_sequences

CASES = [(['10011010', '10110111'], 'RBRB'), (['10101010', '01010101'], 'RBRBRBRB'), (['00010100', '01011100'], 'BRB')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_button_sequences(args, expected):
    assert button_sequences(*args) == expected
