import pytest
import subprocess
import sys

CASES = [('5\n1 2\n3 1\n4 3\n3 5\n2\n2 6\n5 7\n', 'Yes\n5\n6\n6\n5\n7\n'), ('5\n1 2\n3 1\n4 3\n3 5\n3\n2 6\n4 3\n5 7\n', 'No\n'), ('4\n1 2\n2 3\n3 4\n1\n1 0\n', 'Yes\n0\n-1\n-2\n-3\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'tjqas', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
