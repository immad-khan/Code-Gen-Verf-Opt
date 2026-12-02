import pytest
from solution import say_hello

CASES = [(['Captain Kirk'], 'Hello, Captain Kirk'), (['Mr. Spock'], 'Hello, Mr. Spock'), (['Liutenant Uhura'], 'Hello, Liutenant Uhura')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_say_hello(args, expected):
    assert say_hello(*args) == expected
