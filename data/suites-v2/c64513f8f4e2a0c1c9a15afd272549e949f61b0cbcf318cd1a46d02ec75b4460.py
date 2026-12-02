import pytest
import subprocess
import sys

CASES = [('10 10\n0 -100000000\n1 -100000000\n1566 -99999999\n2088 -99999997\n2610 -99999994\n3132 -99999990\n3654 -99999985\n4176 -99999979\n4698 -99999972\n5220 -99999964\n1 2 5\n2 1\n1 1 7\n2 5\n1 5 4\n1 4 2\n2 8\n1 7 9\n2 1\n1 2 10\n', '0.000000 -100000000.000000\n-7.372656 -100002609.996484\n-129.865441 -100003125.430221\n-114.407944 -100007299.454453\n'), ('3 2\n0 0\n1 0\n1566 1\n1 2 1\n2 3\n', '0.000638 -1566.000319\n'), ('3 4\n0 0\n2 0\n2 2\n1 1 2\n2 1\n2 2\n2 3\n', '3.414214 -1.414214\n2.000000 0.000000\n0.585786 -1.414214\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'dVyeS', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
