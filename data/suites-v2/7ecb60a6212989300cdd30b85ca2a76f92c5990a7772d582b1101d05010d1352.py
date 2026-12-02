import pytest
import subprocess
import sys

CASES = [('4\n1 3 2 2\n', 'NO\n'), ('5\n4 2 1 7 2\n', 'YES\n3\n1 2 3\n3 4 5\n1 2 3\n'), ('4\n10 4 49 22\n', 'NO\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'TrjdV', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
