import pytest
import subprocess
import sys

CASES = [('10\n3 4 1 5 7 9 8 10 6 2\n', '29.000000\n'), ('5\n2 3 4 5 1\n', '8.000000\n'), ('9\n4 1 8 6 7 5 2 9 3\n', '33.000000\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'lBGNd', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
