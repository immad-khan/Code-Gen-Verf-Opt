import pytest
import subprocess
import sys

CASES = [('4\n3 11 12 18\n0 0 1 11\n0 11 3 18\n1 0 8 11\n', 'YES\n4\n1\n2\n3\n'), ('1\n0 0 1 1\n', 'YES\n1\n'), ('6\n0 1 1 4\n0 4 1 7\n1 0 2 3\n1 3 2 4\n1 4 2 5\n2 3 3 4\n', 'YES\n2\n1\n3\n4\n3\n2\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'RyTqO', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
