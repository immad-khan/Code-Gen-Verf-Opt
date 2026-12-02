import pytest
import subprocess
import sys

CASES = [('5 5\n420 420 420 420 420\n420 420 420 420 420\n420 420 420 420 420\n420 420 420 420 420\n420 420 420 420 420\n', '0\n'), ('3 3\n51 64 90\n98 38 80\n91 7 54\n', '10\n'), ('6 1\n3\n6\n2\n5\n1\n4\n', '3\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'DCMoc', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
