import pytest
import subprocess
import sys

CASES = [('3 3\n1 0 1\n3 1 2 3\n2 1 2\n1 3\n', 'NO'), ('3 4\n1 1 0\n2 1 2\n2 1 2\n1 3\n1 3\n', 'YES'), ('2 3\n1 0\n1 1\n2 1 2\n1 2\n', 'YES')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'lfRgZ', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
