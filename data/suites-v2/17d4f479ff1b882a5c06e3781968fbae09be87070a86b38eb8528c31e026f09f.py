import pytest
from solution import obfuscate

CASES = [(['Hmm, this would be better with input validation...!'], 'Hmm, this would be better with input validation [dot]  [dot]  [dot] !'), (['af5134@borchmore.edu'], 'af5134 [at] borchmore [dot] edu'), (['sir_k3v1n_wulf@blingblong.net'], 'sir_k3v1n_wulf [at] blingblong [dot] net')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_obfuscate(args, expected):
    assert obfuscate(*args) == expected
