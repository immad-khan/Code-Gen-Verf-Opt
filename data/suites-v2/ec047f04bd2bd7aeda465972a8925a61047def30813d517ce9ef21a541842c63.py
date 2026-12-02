import pytest
import subprocess
import sys

CASES = [('4 4\n5 1 4\n4 3 1 2\n2 4 3 1\n', '-1\n'), ('5 2\n5 2 3\n3 1 4 5 2\n3 5\n', '8\n'), ('4 4\n2 1 11\n1 3 2 4\n1 3 2 4\n', '0\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'NOkGg', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
