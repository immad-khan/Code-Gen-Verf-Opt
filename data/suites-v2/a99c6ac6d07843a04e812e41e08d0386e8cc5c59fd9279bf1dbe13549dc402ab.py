import pytest
from solution import mix_fruit

CASES = [([['watermelon', 'lime', 'tomato']], 9), ([['BlACKbeRrY', 'cOcONuT', 'avoCaDo']], 8), ([['watermelon', 'pEach']], 9)]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_mix_fruit(args, expected):
    assert mix_fruit(*args) == expected
