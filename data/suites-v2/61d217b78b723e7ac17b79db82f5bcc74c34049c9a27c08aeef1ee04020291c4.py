import pytest
from solution import sort_reindeer

CASES = [([[]], []), ([['Sukeharu Yamamoto', 'Juzo Yabu', 'Saburo Shima', 'Shiro Sanada', 'Daisuke Mori']], ['Daisuke Mori', 'Shiro Sanada', 'Saburo Shima', 'Juzo Yabu', 'Sukeharu Yamamoto']), ([['Kenjiro Mori', 'Susumu Mori', 'Akira Mori']], ['Kenjiro Mori', 'Susumu Mori', 'Akira Mori'])]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_sort_reindeer(args, expected):
    assert sort_reindeer(*args) == expected
