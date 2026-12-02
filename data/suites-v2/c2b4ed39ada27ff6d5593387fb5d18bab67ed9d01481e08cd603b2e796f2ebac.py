import pytest
import subprocess
import sys

CASES = [('6\n1 2\n2 3\n3 4\n2 5\n3 6\n', 'No\n'), ('8\n1 2\n1 3\n1 4\n1 8\n7 8\n6 8\n5 8\n', 'No\n'), ('2\n1 2\n', 'Yes\n1\n1 2\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'wdWJF', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
