import pytest
import subprocess
import sys

CASES = [('3\n2 1\naa\n2 1\nd\n12 3\ncdmn\nqweewef\nqs\n\n\n', 'Case 1:\n1\nCase 2:\n52\nCase 3:\n443568031\n71288256\n41317270\n')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'mSJMY', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
