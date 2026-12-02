import pytest
import subprocess
import sys

CASES = [('7 1\n2 3 4 5 7 8 9\n0 3 7 9 5 8 9\n', '0 3 10 16 14 17 18 '), ('10 5\n1 2 3 4 5 6 7 8 9 10\n1 1 1 1 1 1 1 1 1 1\n', '1 2 3 4 5 6 6 6 6 6 '), ('3 0\n1 2 3\n10 20 30\n', '10 20 30 ')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'ceXmb', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
