import pytest
import subprocess
import sys

CASES = [('1\n1\n1\n', '1 \n'), ('6\n6 5 4 3 2 1\n6 5 3 4 2 1\n', '1 1 2 0 1 1 \n'), ('7\n7 6 3 1 5 4 2\n2 3 1 6 4 7 5\n', '7 0 0 0 0 0 0 \n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'TxXIn', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
