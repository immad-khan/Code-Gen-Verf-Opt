import pytest
from solution import convert_my_dollars

CASES = [([40, 'Croatian Kuna'], 'You now have 240 of Croatian Kuna.'), ([7, 'Armenian Dram'], 'You now have 3346 of Armenian Dram.'), ([25, 'Bangladeshi Taka'], 'You now have 2050 of Bangladeshi Taka.')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_convert_my_dollars(args, expected):
    assert convert_my_dollars(*args) == expected
