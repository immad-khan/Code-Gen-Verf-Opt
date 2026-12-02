import pytest
import subprocess
import sys

CASES = [('1\n1 1 3 6\n', '11\n'), ('4\n1 1 2 2\n1 2 2 4\n179 1 179 100000\n5 7 5 7\n', '2\n3\n1\n1\n'), ('2\n57 179 1329 2007\n179 444 239 1568\n', '2325217\n67441\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'mpxZN', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
