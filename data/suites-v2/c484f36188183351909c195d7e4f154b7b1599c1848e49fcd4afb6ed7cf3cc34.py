import pytest
import subprocess
import sys

CASES = [('-1000000000 -1000000000 1000000000 1000000000\n1\n0 0 1\n', '2828427122.74619\n'), ('-2 0 2 0\n2\n-1 0 2\n1 0 2\n', '0\n'), ('-1000000000 -1000000000 1000000000 1000000000\n1\n-1000000000 1000000000 1\n', '2828427124.74619\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'MotpB', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
