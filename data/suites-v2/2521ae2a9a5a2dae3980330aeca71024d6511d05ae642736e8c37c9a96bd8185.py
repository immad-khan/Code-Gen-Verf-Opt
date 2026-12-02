import pytest
import subprocess
import sys

CASES = [('10\n2 1 6818\n3 2 9734\n4 3 2234\n5 4 3394\n6 5 1686\n7 6 3698\n8 7 700\n9 8 716\n10 9 1586\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n', '3698\n'), ('10\n2 1 2464\n3 1 5760\n4 3 9957\n5 1 6517\n6 4 8309\n7 3 3176\n8 7 1982\n9 1 7312\n10 2 3154\n1\n1\n4\n1\n1\n3\n3\n5\n3\n2\n', '7312\n'), ('10\n1 6 4890\n2 6 2842\n3 6 7059\n4 6 3007\n5 6 6195\n7 6 3962\n8 6 3413\n9 6 7658\n10 6 8049\n3\n3\n3\n1\n4\n4\n5\n2\n1\n1\n', '6195\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'XjHCu', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
