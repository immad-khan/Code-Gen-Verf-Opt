import pytest
import subprocess
import sys

CASES = [('3\n0130301201202102033203302203131122023031112010202333033033021210331110110022230021013231130200102022\n', '7980\n'), ('0\n1011101100010110010111010\n', '9525\n'), ('5\n1010100010101000010101001010102020201010100101020\n', '14288\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'fdrwl', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
