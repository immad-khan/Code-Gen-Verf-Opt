import pytest
from solution import to_cents

CASES = [(['$9.70'], 970), (['$9.71'], 971), (['$9.69$4.3.7'], None)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_to_cents(args, expected):
    assert to_cents(*args) == expected
