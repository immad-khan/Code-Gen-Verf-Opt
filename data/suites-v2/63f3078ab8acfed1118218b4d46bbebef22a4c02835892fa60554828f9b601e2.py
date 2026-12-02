import pytest
from solution import char_to_ascii

CASES = [(['aaa'], {'a': 97}), (['hello world'], {'h': 104, 'e': 101, 'l': 108, 'o': 111, 'w': 119, 'r': 114, 'd': 100}), (['a'], {'a': 97})]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_char_to_ascii(args, expected):
    assert char_to_ascii(*args) == expected
