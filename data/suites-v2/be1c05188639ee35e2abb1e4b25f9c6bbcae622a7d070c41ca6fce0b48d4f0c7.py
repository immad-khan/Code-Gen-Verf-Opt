import pytest
from solution import gr33k_l33t

CASES = [(['I do not fear computers. I fear the lack of them.'], 'ι δθ ηθτ fεαπ cθmρμτεπs. ι fεαπ τhε lαcκ θf τhεm.'), (["This Kata's Sensei is Divyansh"], "τhιs κατα's sεηsει ιs διυγαηsh"), (['greekleet'], 'gπεεκlεετ')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_gr33k_l33t(args, expected):
    assert gr33k_l33t(*args) == expected
