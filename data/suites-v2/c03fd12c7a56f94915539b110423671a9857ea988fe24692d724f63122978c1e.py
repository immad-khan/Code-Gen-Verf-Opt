import pytest
import subprocess
import sys

CASES = [('6\n58376259 643910770 5887448 757703054 544067926 902981667\n', '676517605\n'), ('7\n941492387 72235422 449924898 783332532 378192988 592684636 147499872\n', '328894634\n'), ('5\n3 6 9 12 15\n', '36\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'oDrUI', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
