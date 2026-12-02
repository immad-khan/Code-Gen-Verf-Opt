import pytest
import subprocess
import sys

CASES = [('13\n987069 989619 960831 976342 972924 961800 954209 956033 998067 984513 977987 963504 985482\n', '969853.375\n969853.375\n969853.375\n969853.375\n969853.375\n969853.375\n969853.375\n969853.375\n981017.75\n981017.75\n981017.75\n981017.75\n985482\n'), ('10\n3 9 5 5 1 7 5 3 8 7\n', '3\n5.0\n5.0\n5.0\n5.0\n5.0\n5.0\n5.0\n7.5\n7.5\n'), ('4\n7 5 5 7\n', '5.666666666666667\n5.666666666666667\n5.666666666666667\n7\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'ORvzB', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
