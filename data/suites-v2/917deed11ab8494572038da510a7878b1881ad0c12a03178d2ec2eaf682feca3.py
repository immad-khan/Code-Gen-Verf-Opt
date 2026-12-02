import pytest
import subprocess
import sys

CASES = [('5\n0.00001 0.00001 0.00001 0.00001 0.00001\n', '0.000049998\n'), ('6\n0.010924 0.032857 0.021824 0.020356 0.007107 0.082489\n', '0.154629381\n'), ('5\n0.057095 0.046954 0.054676 0.025927 0.080810\n', '0.214634689\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'cPEXA', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
