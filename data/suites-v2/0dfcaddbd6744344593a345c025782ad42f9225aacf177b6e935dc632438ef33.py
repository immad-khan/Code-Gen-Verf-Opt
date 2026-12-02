import pytest
from solution import solution

CASES = [(['breakCamelCase'], 'break Camel Case'), (['camelCase'], 'camel Case'), (['helloWorld'], 'hello World')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_solution(args, expected):
    assert solution(*args) == expected
