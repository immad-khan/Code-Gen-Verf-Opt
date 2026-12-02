import pytest
import subprocess
import sys

CASES = [('5\n1 1 1000000000 1000000000\n1 1 1000000000 1000000000\n1 1 1000000000 1000000000\n1 1 1000000000 1000000000\n1 1 65537 65537\n', '2000000000\n2000000000\n2000000000\n2000000000\n131074\n'), ('2\n1 2 2 2\n1 1 2 2\n', '1\n4\n'), ('1\n1 1 131073 131073\n', '262146\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'nGScD', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
