import pytest
import subprocess
import sys

CASES = [('5\n1 2 3 4 5\n1 2 3 4 5\n', '2\n'), ('6\n4 6 0 0 3 3\n0 5 6 5 0 3\n', '8\n'), ('2\n1 2\n3 4\n', '2\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'tLRsu', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
