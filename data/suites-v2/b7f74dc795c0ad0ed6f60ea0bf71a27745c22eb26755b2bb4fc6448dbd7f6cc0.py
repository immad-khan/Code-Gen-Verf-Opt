import pytest
from solution import decode

CASES = [([123], 'Input is not a string'), (["Ovg'h hdrn rm gsv ulfmgzrm!"], "Let's swim in the fountain!"), (['yvvi'], 'beer')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_decode(args, expected):
    assert decode(*args) == expected
