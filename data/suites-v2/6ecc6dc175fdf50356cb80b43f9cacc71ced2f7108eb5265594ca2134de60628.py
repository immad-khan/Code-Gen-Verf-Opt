import pytest
import subprocess
import sys

CASES = [('93832127295515 2 81 81 3356893052931825 9529965369056042\n93832127295512 1 5\n', '1'), ('1 9999999999999997 2 2 1 0\n2 9999999999999996 10000000000000000\n', '1'), ('626773404875404 3 2 2 47831776 79166971\n626773404875406 7 9401602978112320\n', '5')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'bPvlQ', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
