import pytest
import subprocess
import sys

CASES = [('10 20\n64 70 28 86 100 62 79 86 85 95\n7 10\n6 2\n4 8\n8 10\n9 2\n5 1\n5 3\n8 2\n3 6\n4 3\n9 4\n4 2\n6 9\n7 6\n8 6\n7 3\n8 5\n2 7\n8 7\n7 4\n4\n', '755\n'), ('10 9\n0 1 0 1 2 1 1 1 2 1\n1 7\n6 4\n1 8\n10 7\n1 2\n1 9\n9 3\n5 1\n1 4\n2\n', '3\n'), ('10 10\n1 1 4 1 3 0 4 0 1 0\n3 9\n3 2\n4 5\n10 7\n4 8\n5 3\n5 7\n7 1\n6 7\n1 8\n7\n', '14\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'LvGzt', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
