import pytest
import subprocess
import sys

CASES = [('10\n2 4 10 3 9 1 5 7 8 6\n', '28 0\n'), ('10\n1 2 3 4 6 5 7 9 10 8\n', '6 0\n'), ('4\n1 2 4 3\n', '2 0\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'DQsnf', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
