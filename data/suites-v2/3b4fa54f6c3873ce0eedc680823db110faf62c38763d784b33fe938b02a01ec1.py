import pytest
import subprocess
import sys

CASES = [('5\n-10 -100 -100 -10 -20 -5 -1 2 3\n', '251\n'), ('4\n717 473 344 -51 -548 703 -869\n', '3603\n'), ('5\n-1 -2 -3 -4 -5 -6 -7 8 9\n', '45\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'XYMNT', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
