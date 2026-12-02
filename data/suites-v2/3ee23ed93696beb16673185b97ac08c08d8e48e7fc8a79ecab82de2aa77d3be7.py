import pytest
import subprocess
import sys

CASES = [('2 2\n0 1 2 3\n2 5\n0 4\n', '1.5\n2.25\n3.25\n'), ('2 0\n1 1 1 1\n', '1.0\n'), ('1 0\n2 3\n', '2.5\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'zSbwP', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
