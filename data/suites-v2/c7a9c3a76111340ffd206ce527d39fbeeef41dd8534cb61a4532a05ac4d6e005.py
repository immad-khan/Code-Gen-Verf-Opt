import pytest
import subprocess
import sys

CASES = [('3\n10 71 84 33 6 47 23 25\n', '81\n94\n155\n155\n155\n155\n155\n'), ('2\n1 2 3 1\n', '3\n4\n5\n'), ('4\n75 26 45 72 81 47 97 97 2 2 25 82 84 17 56 32\n', '101\n120\n147\n156\n156\n178\n194\n194\n194\n194\n194\n194\n194\n194\n194\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'CudgS', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
