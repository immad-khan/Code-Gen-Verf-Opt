import pytest
import subprocess
import sys

CASES = [('4 10 5 7\n0 4 6 10\n', '2\n5 7\n'), ('4 300 4 5\n0 298 299 300\n', '1\n294\n'), ('6 100 70 71\n0 50 51 90 91 100\n', '1\n20\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'FDtrm', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
