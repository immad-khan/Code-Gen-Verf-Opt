import pytest
import subprocess
import sys

CASES = [('0 0 1940 9810\n1000 1000\n-194 -981\n-194 -981\n', '6666651.666662917\n'), ('0 0 0 1\n1000 1\n0 999\n0 999\n', '0.0005002501250625312\n'), ('0 1000 0 0\n50 10\n-49 0\n49 0\n', '20.0\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'IdpYA', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
