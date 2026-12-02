import pytest
import subprocess
import sys

CASES = [('2 2\nab\nabc\nab\n', '1 1\n'), ('5 2\n1\n2\n3\n11\n22\n22\n', '9 15\n'), ('6 3\nab\nac\nad\nabc\nabd\nabe\nabc\n', '9 11\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'Yblhi', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
