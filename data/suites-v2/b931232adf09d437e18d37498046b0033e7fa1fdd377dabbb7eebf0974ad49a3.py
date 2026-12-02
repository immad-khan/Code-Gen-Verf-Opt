import pytest
import subprocess
import sys

CASES = [('5\n11636\n9 2 2 1 3 8 1 7 5\n', '99836\n'), ('11\n42828727593\n8 8 7 5 6 5 4 8 9\n', '58888727593\n'), ('1\n3\n4 9 9 6 8 4 5 5 5\n', '9\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'OGdJk', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
