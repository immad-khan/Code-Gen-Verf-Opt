import pytest
import subprocess
import sys

CASES = [('2\n00 2\n11 1\n', '3\n'), ('5\n01 1\n01 1\n10 1\n10 1\n01 1\n', '4\n'), ('6\n11 1\n00 1\n00 1\n00 1\n00 1\n00 1\n', '2\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'BZdTm', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
