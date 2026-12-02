import pytest
import subprocess
import sys

CASES = [('5\n11010\n5\n2 1 4\n3 5 1\n4 2 1\n4 5 1\n2 4 2\n', 'No\nYes\nYes\nNo\nYes\n'), ('10\n1100111011\n10\n10 10 1\n5 4 5\n6 10 1\n10 10 1\n10 10 1\n5 5 4\n6 10 1\n4 6 4\n10 10 1\n6 10 1\n', 'Yes\nNo\nYes\nYes\nYes\nYes\nYes\nYes\nYes\nYes\n'), ('3\n010\n3\n1 3 1\n1 3 1\n3 2 1\n', 'Yes\nYes\nNo\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'fOZBG', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
