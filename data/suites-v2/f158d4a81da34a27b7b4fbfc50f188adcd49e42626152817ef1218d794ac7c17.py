import pytest
import subprocess
import sys

CASES = [('1002 0 1001 0 0 0\n1\n1000 0\n', '1001.0\n'), ('1 10000 10000 1 0 0\n2\n1 100\n100 1\n', '10200.01499962502\n'), ('100000001 100000001 100000000 100000000 1 1\n1\n1 0\n', '141421356.53020272\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'Ogzvr', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
