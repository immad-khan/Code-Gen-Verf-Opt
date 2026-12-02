import pytest
import subprocess
import sys

CASES = [('10 1 1\n10 10\n1\n20\n5\n9\n', '50\n'), ('1000000000 3 2\n1000000000 99\n2 4 3\n20 10 40\n4 15\n10 80\n', '1999999992\n'), ('1000000000 3 2\n1000000000 1\n2 4 3\n20 10 40\n4 15\n10 80\n', '1000000000000000000\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'QhJcS', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
