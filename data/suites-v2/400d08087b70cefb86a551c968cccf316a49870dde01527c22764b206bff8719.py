import pytest
from solution import vowel_back

CASES = [(['bringonthebootcamp'], 'kaiwpnwtqaknntbvvy'), (['testcase'], 'tabtbvba'), (['returnofthespacecamel'], 'aatpawnftqabyvbabvvau')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_vowel_back(args, expected):
    assert vowel_back(*args) == expected
