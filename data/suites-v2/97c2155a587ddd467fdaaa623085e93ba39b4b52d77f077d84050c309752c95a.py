import pytest
from solution import encode

CASES = [(['ABCD'], '1234'), (['ZzzzZ'], '2626262626'), (['this is a long string!! Please [encode] @C0RrEctly'], '208919 919 1 1215147 1920189147!! 161251195 [51431545] @30181853201225')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_encode(args, expected):
    assert encode(*args) == expected
