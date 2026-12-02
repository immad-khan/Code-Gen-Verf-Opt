import pytest
from solution import mobile_keyboard

CASES = [(['123'], 3), ([''], 0), (['longwordwhichdontreallymakessense'], 107)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_mobile_keyboard(args, expected):
    assert mobile_keyboard(*args) == expected
