import pytest
import subprocess
import sys

CASES = [('6 3 4\n3\n1\n3\n2\n', 'No\nNo\nYes\nNo\nNo\nNo\n'), ('10 13 15\n3\n1\n4\n1\n5\n9\n2\n6\n5\n3\n5\n8\n9\n7\n9\n', 'No\nNo\nNo\nNo\nYes\nNo\nNo\nNo\nYes\nNo\n'), ('6 5 4\n3\n1\n3\n2\n', 'Yes\nYes\nYes\nYes\nYes\nYes\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'zULJk', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
