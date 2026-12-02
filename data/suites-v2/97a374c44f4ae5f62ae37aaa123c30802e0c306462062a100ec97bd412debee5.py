import pytest
from solution import primeFactors

CASES = [([775878912], '(2**8)(3**4)(17)(31)(71)'), ([18195729], '(3)(17**2)(31)(677)'), ([933555431], '(7537)(123863)')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_primeFactors(args, expected):
    assert primeFactors(*args) == expected
