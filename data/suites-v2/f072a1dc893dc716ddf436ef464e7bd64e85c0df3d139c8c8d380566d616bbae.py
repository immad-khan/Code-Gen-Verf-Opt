import pytest
import subprocess
import sys

CASES = [('10\n>>>>>>>>><\n1 1 1 1 1 1 1 1 1 5\n', 'INFINITE\n'), ('10\n>>>>>>>>><\n1 1 1 1 1 1 1 1 1 1\n', 'INFINITE\n'), ('10\n>>>>>>>>>>\n1 1 1 1 1 1 1 1 1 100\n', 'FINITE\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'Asfpz', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
