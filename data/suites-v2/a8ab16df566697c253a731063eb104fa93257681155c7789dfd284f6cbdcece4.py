import pytest
import subprocess
import sys

CASES = [('2\n109 0 1\n205 0 1\n1 2\n', '-1'), ('7\n3 1 0\n5 0 1\n16 0 1\n64 0 1\n37 1 0\n97 1 1\n36 1 0\n7 1\n1 4\n4 5\n2 4\n4 6\n1 3\n', '18'), ('5\n67 0 0\n96 1 0\n40 0 1\n59 0 0\n17 0 0\n4 5\n1 4\n5 2\n5 3\n', '34')]
@pytest.mark.parametrize("stdin, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_stdio(stdin, expected):
    run = subprocess.run([sys.executable, '-B', 'solution.py'], input=stdin, text=True, capture_output=True)
    if run.returncode == 0 and not run.stdout and expected.strip():
        run = subprocess.run([sys.executable, '-B', '-c', "import solution; fn = getattr(solution, 'ceJGl', None) or getattr(solution, 'main'); fn()"], input=stdin, text=True, capture_output=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == expected.strip()
