import pytest
import subprocess
import sys

CASES = [('3\n0 0 1\n', '-1\n'), ('1\n2103\n', '0\n'), ('20\n55 21 46 36 40 11 12 59 58 2 48 7 86 52 47 48 17 4 72 30\n', '3736\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'qeFzN', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
