import pytest
import subprocess
import sys

CASES = [('3\n0 8 8\n8 0 16\n8 16 0\n', '2 4 4 '), ('3\n0 30000 30000\n30000 0 900000000\n30000 900000000 0\n', '1 30000 30000 '), ('3\n0 6 6\n6 0 4\n6 4 0\n', '3 2 2 ')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'BgAes', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
