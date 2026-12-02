import pytest
import subprocess
import sys

CASES = [('2\n2 0\n0 0\n', 'YES\n2 1 \n'), ('2\n0 1\n1 0\n', 'YES\n2 1 \n'), ('3\n0 1\n3 0\n1 0\n', 'YES\n2 3 1 \n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'NPqyG', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
