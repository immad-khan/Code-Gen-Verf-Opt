import pytest
import subprocess
import sys

CASES = [('3 3\n2 2 1\n2 3 1\n', 'Impossible\n'), ('3 3\n3 2 1\n1 2 3\n', 'Possible\n3 2 1 \n'), ('3 3\n1 1 1\n1 2 2\n', 'Impossible\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'BijIL', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
