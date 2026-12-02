import pytest
import subprocess
import sys

CASES = [('5 9\n4 4 2 3 2\n5\n1 4 2 3 5\n', 'YES\nYES\nYES\nYES\nYES\n'), ('6 15\n4 3 5 4 2 1\n6\n1 2 3 4 5 6\n', 'NO\nNO\nYES\nNO\nNO\nYES\n'), ('4 10\n3 4 3 3\n2\n4 3\n', 'NO\nYES\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'RAFQG', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
