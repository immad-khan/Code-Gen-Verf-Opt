import pytest
import subprocess
import sys

CASES = [('13 78\n3 12\n10 12\n8 10\n2 3\n5 9\n1 7\n8 13\n1 10\n11 13\n4 11\n5 11\n1 13\n5 12\n10 11\n5 10\n6 12\n1 2\n1 6\n6 13\n9 10\n1 12\n2 7\n4 13\n7 9\n2 8\n4 8\n1 8\n7 13\n5 8\n6 9\n5 13\n7 11\n2 13\n12 13\n4 10\n4 9\n1 3\n6 10\n10 13\n3 10\n1 5\n2 9\n3 5\n11 12\n8 9\n4 7\n6 11\n2 10\n2 4\n3 4\n4 6\n8 12\n4 5\n7 10\n8 11\n2 11\n5 6\n3 9\n3 8\n9 12\n1 11\n3 7\n9 11\n7 8\n1 9\n4 12\n3 6\n5 7\n7 12\n2 5\n9 13\n2 6\n2 12\n3 13\n6 7\n6 8\n3 11\n1 4\n', '12\n'), ('3 3\n2 3\n1 2\n1 3\n', '2\n'), ('5 10\n4 5\n3 4\n1 2\n1 4\n3 5\n1 5\n1 3\n2 3\n2 5\n2 4\n', '4\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'jWOkN', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
