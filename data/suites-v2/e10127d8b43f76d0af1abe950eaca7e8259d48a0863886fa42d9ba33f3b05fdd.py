import pytest
import subprocess
import sys

CASES = [('13 20 9\n2 9 2 2 5 11 10 10 13 4 6 11 14\n', '1\n'), ('3 6 3\n2 2 2\n', '3\n'), ('10 49 11\n5 18 1 19 11 11 16 5 6 6\n', '3\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'PsUcm', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
