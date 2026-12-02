import pytest
import subprocess
import sys

CASES = [('30 30\n1 13\n1 8\n1 15\n1 14\n1 23\n1 2\n1 22\n1 20\n1 7\n1 9\n1 5\n1 30\n1 1\n1 24\n1 21\n1 6\n1 27\n1 4\n1 25\n1 28\n1 10\n1 16\n1 26\n1 19\n1 29\n1 11\n1 17\n1 18\n1 12\n1 3\n', '0\n'), ('5 30\n23 2 27 23 8 10 14 1 6 28 7 18 16 17 12 9 25 5 3 11 13 26 21 29\n20 24 30 16 10 17 18 21 15 9 6 2 13 26 14 22 3 27 23 7 12\n23 17 6 15 7 18 3 1 29 26 22 23 30 24 9 10 19 2 13 5 14 21 16 27\n23 3 4 22 16 14 6 24 17 13 19 12 21 18 27 7 26 23 8 9 10 2 11 28\n19 14 27 26 9 23 21 25 24 29 6 3 8 10 2 1 13 18 17 19\n', '13\n'), ('30 5\n3 3 4 5\n5 4 3 1 2 5\n2 5 3\n3 5 3 4\n3 3 5 1\n4 3 1 5 2\n4 2 3 1 5\n4 1 4 5 3\n2 3 5\n3 4 3 5\n3 3 5 1\n3 5 3 1\n3 5 2 3\n4 2 5 3 4\n2 3 5\n4 2 5 1 3\n3 5 4 3\n4 4 5 3 2\n4 5 2 3 4\n2 5 3\n3 5 3 4\n3 3 2 5\n2 3 5\n3 1 3 5\n3 2 5 3\n5 1 2 4 5 3\n2 5 3\n3 5 3 1\n5 1 3 2 4 5\n4 5 2 4 3\n', '2\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'RZzfG', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
