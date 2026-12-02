import pytest
import subprocess
import sys

CASES = [('3\n77 77 77\n77 77\n77\n', '77\n77\n'), ('3\n1 2 3\n3 2\n2\n', '1\n3\n'), ('6\n1 4 3 3 5 7\n3 7 5 4 3\n4 3 7 5\n', '1\n3\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'rWEdY', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
