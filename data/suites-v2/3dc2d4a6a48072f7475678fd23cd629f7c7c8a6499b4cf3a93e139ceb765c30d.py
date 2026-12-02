import pytest
import subprocess
import sys

CASES = [('6 5\n2 6\n5 2\n4 3\n6 6\n2 5\n', '2\n'), ('5 5\n2 2\n5 3\n2 3\n5 1\n4 4\n', '1\n'), ('5 1\n2 3\n', '4\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'LAWIP', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
