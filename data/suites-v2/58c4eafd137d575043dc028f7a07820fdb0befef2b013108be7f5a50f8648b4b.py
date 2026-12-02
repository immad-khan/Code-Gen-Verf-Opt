import pytest
import subprocess
import sys

CASES = [('5 1 2\n1 1\n4 3\n6 1\n5 5\n4 8\n', '4\n'), ('6 2 3\n1 3\n5 3\n3 5\n8 4\n4 7\n2 5\n', '4\n'), ('8 1 2\n1 5\n4 3\n8 2\n4 7\n8 8\n3 3\n6 6\n4 8\n', '7\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'RPuSM', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
